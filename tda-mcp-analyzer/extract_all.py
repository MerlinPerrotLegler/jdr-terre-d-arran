#!/usr/bin/env python3
"""Script d'extraction autonome — Terre d'Arran.

Usage:
    ANTHROPIC_API_KEY=sk-... python extract_all.py
    python extract_all.py --provider local
    python extract_all.py --provider local --book livret-joueur --start 5
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

try:
    import anthropic as anthropic_sdk
except ImportError:
    anthropic_sdk = None

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

sys.path.insert(0, str(Path(__file__).parent))
from src import pdf_handler, entity_parser, obsidian_writer, progress_tracker

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCES_PATH = os.environ.get("SOURCES_PATH", str(BASE_DIR / "obsidian/00-Sources"))
VAULT_PATH   = os.environ.get("VAULT_PATH",   str(BASE_DIR / "obsidian"))
PROMPT_PATH  = os.environ.get("PROMPT_PATH",  str(BASE_DIR / "prompt-extraction-tda.md"))
CHUNK_SIZE   = int(os.environ.get("CHUNK_SIZE", "12000"))
CHUNK_OVERLAP = int(os.environ.get("CHUNK_OVERLAP", "1500"))
MODEL        = os.environ.get("TDA_MODEL", "claude-sonnet-4-6")
LOCAL_MODEL  = os.environ.get("LOCAL_MODEL_ID", "Qwen/Qwen2.5-3B-Instruct")

_GREEN  = "\033[32m"
_YELLOW = "\033[33m"
_RED    = "\033[31m"
_RESET  = "\033[0m"
_BOLD   = "\033[1m"

BOOK_ALIASES = {
    "livret-joueur": "Les Règles - TdA_LivretJoueur_compressed",
    "livre-meneur":  "Les Règles - tda-02-livre-du-meneur-arran-web-v1_compress_compressed",
}


class LocalAnalyzer:
    def __init__(self, model_id: str) -> None:
        self.model_id = model_id
        self.device = "mps" if torch.backends.mps.is_available() else "cpu"
        self.dtype = torch.float16 if self.device == "mps" else torch.float32
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_id,
            trust_remote_code=True,
            local_files_only=True,
        )
        self.model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=self.dtype,
            trust_remote_code=True,
            attn_implementation="eager",
            local_files_only=True,
        )
        self.model = self.model.to(self.device)
        self.model.eval()
        if self.tokenizer.pad_token_id is None and self.tokenizer.eos_token_id is not None:
            self.tokenizer.pad_token = self.tokenizer.eos_token

    def analyze(self, prompt: str, max_new_tokens: int = 1024) -> str:
        messages = [
            {
                "role": "system",
                "content": (
                    "Tu es un moteur d'extraction pour un vault Obsidian. "
                    "Réponds uniquement en Markdown, sans commentaire hors de la structure demandée."
                ),
            },
            {"role": "user", "content": prompt},
        ]

        if hasattr(self.tokenizer, "apply_chat_template"):
            prompt_text = self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )
        else:
            prompt_text = prompt

        inputs = self.tokenizer(prompt_text, return_tensors="pt")
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.inference_mode():
            output_ids = self.model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )

        generated = output_ids[0][inputs["input_ids"].shape[1]:]
        return self.tokenizer.decode(generated, skip_special_tokens=True).strip()


def load_prompt() -> str:
    p = Path(PROMPT_PATH)
    if p.exists():
        return p.read_text(encoding="utf-8")
    print(f"{_RED}⚠ Prompt non trouvé : {PROMPT_PATH}{_RESET}")
    sys.exit(1)


def build_user_message(prompt: str, chunk: pdf_handler.PdfChunk, known: list[str], provider: str) -> str:
    known_str = ", ".join(known) if known else "aucune"
    if provider == "local":
        prompt_block = (
            "Tu extrais des entités de jeu de rôle à partir d'un extrait de livre.\n"
            "Réponds uniquement en Markdown. Ne fournis que les entités réellement présentes.\n"
            "Pour chaque entité, commence par une ligne EXACTEMENT du type <!-- ENTITY: categorie/sous-categorie/NomDeLentite -->.\n"
            "Le dernier segment doit toujours être le nom exact de l'entité, jamais une catégorie seule.\n"
            "Exemple: <!-- ENTITY: Regles/Personnage/Competences/Esquive -->.\n"
            "Catégories possibles: Regles/Personnage/Profils, Regles/Personnage/Competences, Regles/Personnage/Traits, "
            "Regles/Mecanique, Lieux/Villes, Lieux/Donjons, Lieux/Regions, Lieux/Points-d-interet, Factions, PNJ, "
            "Bestiaire, Equipement/Armes, Equipement/Armures, Equipement/Objets, Magie/Sorts, Magie/Rituels, "
            "Magie/Domaines, Tables.\n"
            "Respecte le frontmatter YAML. N'invente rien. Si une information est incertaine, marque-la clairement."
        )
    else:
        prompt_block = prompt
    return (
        "Tu es un moteur d'extraction. Réponds uniquement avec du Markdown exploitable, sans explication.\n\n"
        f"## Prompt d'extraction\n\n{prompt_block}\n\n"
        f"---\n\n"
        f"## Entités déjà extraites (ne pas dupliquer inutilement)\n\n{known_str}\n\n"
        f"---\n\n"
        f"## Texte à analyser\n\n"
        f"**Source :** Livre `{chunk.book_id}`, pages {chunk.page_start}–{chunk.page_end}\n"
        f"**Section :** {chunk.section_hint or 'Non détectée'}\n"
        f"**Chunk ID :** {chunk.id}\n\n"
        f"```\n{chunk.text}\n```"
    )
    

def analyze_chunk_anthropic(client: Any, prompt: str, chunk: pdf_handler.PdfChunk, known: list[str]) -> str:
    user_msg = build_user_message(prompt, chunk, known, provider="anthropic")
    response = client.messages.create(
        model=MODEL,
        max_tokens=8192,
        messages=[{"role": "user", "content": user_msg}],
    )
    return response.content[0].text


def analyze_chunk_local(analyzer: LocalAnalyzer, prompt: str, chunk: pdf_handler.PdfChunk, known: list[str]) -> str:
    user_msg = build_user_message(prompt, chunk, known, provider="local")
    return analyzer.analyze(user_msg)


def process_book(provider: str, engine: Any, book_id: str, start_chunk: int = 0, limit: int = 0) -> None:
    prompt = load_prompt()
    print(f"\n{_BOLD}📚 Livre : {book_id}{_RESET}")

    print("  Extraction des chunks...")
    chunks = pdf_handler.extract_and_chunk(book_id, SOURCES_PATH, CHUNK_SIZE, CHUNK_OVERLAP)
    print(f"  {len(chunks)} chunks ({len(chunks) - start_chunk} à traiter depuis chunk {start_chunk + 1})")

    progress = progress_tracker.load(VAULT_PATH)
    progress_tracker.register_book(progress, book_id, len(chunks))
    progress_tracker.save(progress)

    known_entities: list[str] = []

    processed_this_book = 0
    for i, chunk in enumerate(chunks):
        if i < start_chunk:
            continue
        if limit > 0 and processed_this_book >= limit:
            break

        print(f"\n  [{i+1}/{len(chunks)}] {chunk.id} — p{chunk.page_start}-{chunk.page_end} — {len(chunk.text)} chars")
        if chunk.section_hint:
            print(f"         Section : {chunk.section_hint[:60]}")

        try:
            if provider == "anthropic":
                markdown = analyze_chunk_anthropic(engine, prompt, chunk, known_entities)
            else:
                markdown = analyze_chunk_local(engine, prompt, chunk, known_entities)

            entities = entity_parser.parse_entities(markdown, chunk.id)
            result = obsidian_writer.write_entities(entities, VAULT_PATH)

            new_names = [e.name for e in entities]
            known_entities.extend(new_names)
            known_entities = known_entities[-200:]  # garde les 200 derniers pour éviter un prompt trop long

            progress = progress_tracker.load(VAULT_PATH)
            progress_tracker.mark_chunk_done(
                progress, book_id,
                len(result["files_created"]),
                result["conflicts_detected"],
            )
            progress_tracker.update_entity_counts(progress, VAULT_PATH)
            progress_tracker.save(progress)

            created = len(result["files_created"])
            updated = len(result["files_updated"])
            conflicts = len(result["conflicts_detected"])
            print(f"         {_GREEN}✓ {created} créés, {updated} mis à jour{_RESET}"
                  + (f", {_YELLOW}{conflicts} conflits{_RESET}" if conflicts else ""))
            if result["files_created"]:
                for f in result["files_created"][:5]:
                    print(f"           + {f}")
                if created > 5:
                    print(f"           ... et {created - 5} autres")

        except Exception as e:
            if anthropic_sdk is not None and isinstance(e, anthropic_sdk.RateLimitError):
                print(f"  {_YELLOW}⏳ Rate limit — pause 60s{_RESET}")
                time.sleep(60)
                # retry
                markdown = analyze_chunk_anthropic(engine, prompt, chunk, known_entities)
                entities = entity_parser.parse_entities(markdown, chunk.id)
                obsidian_writer.write_entities(entities, VAULT_PATH)
                continue
            print(f"  {_RED}✗ Erreur chunk {chunk.id} : {e}{_RESET}")
            continue

        # Petite pause pour éviter le rate limit
        time.sleep(1)
        processed_this_book += 1

    print(f"\n{_GREEN}{_BOLD}✅ Livre terminé : {book_id}{_RESET}")
    _print_summary()


def _print_summary() -> None:
    progress = progress_tracker.load(VAULT_PATH)
    s = progress_tracker.summary(progress)
    print(f"\n{'─'*50}")
    print(f"  Livres : {s['books_processed']}/{s['total_books']}")
    print(f"  Chunks : {s['chunks_processed']}/{s['total_chunks']} ({s['percent']}%)")
    print(f"  Fichiers écrits : {s['files_written']}")
    print(f"  Conflits : {s['conflicts_count']}")
    entities = s['entities_found']
    print(f"  Entités :")
    for k, v in entities.items():
        if v > 0:
            print(f"    {k}: {v}")
    print(f"{'─'*50}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extraction TdA vers vault Obsidian")
    parser.add_argument("--book", choices=list(BOOK_ALIASES.keys()) + ["all"], default="all",
                        help="Livre à traiter (défaut: all)")
    parser.add_argument("--start", type=int, default=0, metavar="N",
                        help="Commencer à partir du chunk N (0-indexé)")
    parser.add_argument("--limit", type=int, default=0, metavar="N",
                        help="Limiter le nombre de chunks traités par livre (0 = sans limite)")
    parser.add_argument("--provider", choices=["auto", "anthropic", "local"], default="auto",
                        help="Moteur d'analyse (défaut: auto)")
    parser.add_argument("--summary", action="store_true", help="Afficher uniquement le résumé de progression")
    args = parser.parse_args()

    if args.summary:
        _print_summary()
        return

    # Assurer que la structure du vault existe
    obsidian_writer.create_vault_structure(VAULT_PATH)

    books_to_process = list(BOOK_ALIASES.values()) if args.book == "all" else [BOOK_ALIASES[args.book]]

    provider = args.provider
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if provider == "auto":
        provider = "anthropic" if api_key else "local"
    if provider == "anthropic" and not api_key:
        print(f"{_YELLOW}⚠ ANTHROPIC_API_KEY absente, bascule sur le moteur local.{_RESET}")
        provider = "local"

    if provider == "anthropic":
        if anthropic_sdk is None:
            print(f"{_RED}❌ Le package anthropic est manquant dans cet environnement.{_RESET}")
            sys.exit(1)
        engine = anthropic_sdk.Anthropic(api_key=api_key)
    else:
        engine = LocalAnalyzer(LOCAL_MODEL)
    print(f"{_BOLD}Moteur : {provider}{_RESET}" + (f" ({LOCAL_MODEL})" if provider == "local" else f" ({MODEL})"))

    for book_id in books_to_process:
        start = args.start if len(books_to_process) == 1 else 0
        process_book(provider, engine, book_id, start_chunk=start, limit=args.limit)

    print(f"\n{_BOLD}🎉 Extraction complète !{_RESET}")
    _print_summary()


if __name__ == "__main__":
    main()
