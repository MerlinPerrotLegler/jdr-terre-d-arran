#!/usr/bin/env python3
"""Apply one extracted chunk under an exclusive lock, then move its JSON to chunks/done.

Usage:
    python3 apply_chunk.py /abs/path/chunks/extracted/<json-stem>.md
"""
import fcntl
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))

from src import entity_parser, obsidian_writer, progress_tracker

VAULT = ROOT / "obsidian"
CHUNKS = ROOT / "chunks"
LOCK = CHUNKS / ".apply.lock"
APPLIED = CHUNKS / ".applied-ids.txt"

BOOK_TOTALS = {
    "Les Règles - TdA_LivretJoueur_compressed": 57,
    "Les Règles - tda-02-livre-du-meneur-arran-web-v1_compress_compressed": 56,
}


def _body_and_sources(text: str) -> tuple[str, str]:
    marker = "\n---\n## Source supplémentaire\n"
    idx = text.find(marker)
    if idx == -1:
        return text.rstrip(), ""
    return text[:idx].rstrip(), text[idx:]


def _write_entities(entities: list[entity_parser.Entity]) -> dict:
    created = []
    updated = []
    upgraded = []
    conflicts = []

    for entity in entities:
        safe_name = obsidian_writer._safe_filename(entity.name)
        target_dir = VAULT / entity.vault_path
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / f"{safe_name}.md"
        source_note = (
            f"\n\n---\n## Source supplémentaire\n"
            f"- Livre: `{entity.source_book}` (chunk `{entity.chunk_id}`)\n"
        )

        if not target_file.exists():
            target_file.write_text(entity.content.rstrip() + source_note, encoding="utf-8")
            created.append(str(target_file.relative_to(VAULT)))
            continue

        existing = target_file.read_text(encoding="utf-8")
        conflict = obsidian_writer._detect_contradiction(existing, entity.content, entity.name)
        if conflict:
            conflicts.append(conflict)

        body, sources = _body_and_sources(existing)
        new_body = entity.content.rstrip()
        replace = ("*Incertain:*" in body) and (len(new_body) > len(body) + 80)
        if source_note.strip() in existing and not replace:
            updated.append(str(target_file.relative_to(VAULT)))
            continue

        if replace:
            target_file.write_text(new_body + sources + source_note, encoding="utf-8")
            upgraded.append(str(target_file.relative_to(VAULT)))
        else:
            target_file.write_text(existing.rstrip() + source_note, encoding="utf-8")
        updated.append(str(target_file.relative_to(VAULT)))

    obsidian_writer.rebuild_tag_index(str(VAULT))
    return {
        "files_created": created,
        "files_updated": updated,
        "files_upgraded": upgraded,
        "conflicts_detected": conflicts,
        "entities_processed": len(entities),
    }


def _load_applied() -> set[str]:
    if not APPLIED.exists():
        return set()
    return {line.strip() for line in APPLIED.read_text(encoding="utf-8").splitlines() if line.strip()}


def _save_applied(ids: set[str]) -> None:
    APPLIED.write_text("\n".join(sorted(ids)) + "\n", encoding="utf-8")


def apply(md_path: Path) -> dict:
    stem = md_path.stem
    pending = CHUNKS / f"{stem}.json"
    done = CHUNKS / "done" / f"{stem}.json"
    meta_path = pending if pending.exists() else done
    if not meta_path.exists():
        raise SystemExit(f"JSON introuvable pour {stem}")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    chunk_id = meta["id"]
    book_id = meta["book_id"]
    markdown = md_path.read_text(encoding="utf-8")

    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("a", encoding="utf-8") as lockf:
        fcntl.flock(lockf, fcntl.LOCK_EX)
        applied = _load_applied()
        if chunk_id in applied:
            if pending.exists():
                done.parent.mkdir(parents=True, exist_ok=True)
                pending.rename(done)
            return {"chunk_id": chunk_id, "status": "already-applied"}

        entities = entity_parser.parse_entities(markdown, chunk_id)
        result = _write_entities(entities) if entities else {
            "files_created": [],
            "files_updated": [],
            "files_upgraded": [],
            "conflicts_detected": [],
            "entities_processed": 0,
        }

        progress = progress_tracker.load(str(VAULT))
        if not any(book.book_id == book_id for book in progress.books):
            progress_tracker.register_book(progress, book_id, BOOK_TOTALS.get(book_id, 1))
        progress_tracker.mark_chunk_done(
            progress,
            book_id,
            len(result["files_created"]),
            result["conflicts_detected"],
        )
        progress_tracker.update_entity_counts(progress, str(VAULT))
        progress_tracker.save(progress)

        applied.add(chunk_id)
        _save_applied(applied)
        if pending.exists():
            done.parent.mkdir(parents=True, exist_ok=True)
            pending.rename(done)

        result["chunk_id"] = chunk_id
        result["status"] = "applied"
        return result


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: apply_chunk.py <extracted.md>")
    md_path = Path(sys.argv[1]).resolve()
    if not md_path.exists():
        raise SystemExit(f"fichier introuvable: {md_path}")
    print(json.dumps(apply(md_path), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
