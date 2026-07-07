"""Write and merge entity files into the Obsidian vault for Terre d'Arran."""

import re
from pathlib import Path

from .entity_parser import Entity

VAULT_FOLDERS = [
    "00-Sources",
    "01-Regles/Personnage/Profils",
    "01-Regles/Personnage/Competences",
    "01-Regles/Personnage/Traits",
    "01-Regles/Mecanique",
    "02-Lieux/Villes",
    "02-Lieux/Donjons",
    "02-Lieux/Regions",
    "02-Lieux/Points-d-interet",
    "03-Factions",
    "04-PNJ",
    "05-Bestiaire",
    "06-Equipement/Armes",
    "06-Equipement/Armures",
    "06-Equipement/Objets",
    "07-Magie/Sorts",
    "07-Magie/Rituels",
    "07-Magie/Domaines",
    "08-Tables",
    "09-Tags",
]

_OBSIDIAN_APP_JSON = """{
  "legacyEditor": false,
  "livePreview": true
}
"""

_INDEX_TEMPLATE = """---
tags: [#index]
---

# Index : {folder_name}

> Généré automatiquement. Mettre à jour après chaque analyse.

## Contenu

<!-- Les fichiers de ce dossier apparaîtront ici après analyse -->

## Sous-dossiers

<!-- Les sous-dossiers apparaîtront ici -->
"""

_ROOT_INDEX = """---
tags: [#index, #vault-root]
---

# Vault MJ — Terre d'Arran

Vault Obsidian pour Maître du Jeu, généré depuis les livres de règles officiels.

## Navigation rapide

| Section | Contenu |
|---------|---------|
| [[01-Regles/INDEX\\|01 — Règles]] | Profils, Compétences, Traits, Mécanique |
| [[02-Lieux/INDEX\\|02 — Lieux]] | Villes, Donjons, Régions, Points d'intérêt |
| [[03-Factions/INDEX\\|03 — Factions]] | Guildes, organisations et factions |
| [[04-PNJ/INDEX\\|04 — PNJ]] | Personnages non-joueurs |
| [[05-Bestiaire/INDEX\\|05 — Bestiaire]] | Monstres et créatures |
| [[06-Equipement/INDEX\\|06 — Équipement]] | Armes, armures, objets |
| [[07-Magie/INDEX\\|07 — Magie]] | Sorts, rituels, domaines |
| [[08-Tables/INDEX\\|08 — Tables]] | Tables aléatoires |
| [[09-Tags/INDEX\\|09 — Tags]] | Index global des tags du vault |

## Sources analysées

<!-- Liste des PDFs analysés -->
"""

_TAG_INDEX_HEADER = """---
tags: [#index, #tags, #navigation]
---

# Index des tags

> Généré automatiquement à partir des tags du vault. Mettre à jour après chaque analyse.

## Résumé

| Tag | Occurrences |
|-----|-------------|
{summary_rows}
"""


def create_vault_structure(vault_path: str) -> dict:
    """Create all vault folders and initial INDEX files."""
    vault = Path(vault_path)
    folders_created = []

    for folder in VAULT_FOLDERS:
        target = vault / folder
        target.mkdir(parents=True, exist_ok=True)
        folders_created.append(str(folder))

        index_file = target / "INDEX.md"
        if not index_file.exists():
            index_file.write_text(_INDEX_TEMPLATE.format(folder_name=target.name), encoding="utf-8")

    root_index = vault / "INDEX.md"
    if not root_index.exists():
        root_index.write_text(_ROOT_INDEX, encoding="utf-8")
    else:
        _ensure_root_index_has_tag_link(root_index)

    obsidian_dir = vault / ".obsidian"
    obsidian_dir.mkdir(exist_ok=True)
    app_json = obsidian_dir / "app.json"
    if not app_json.exists():
        app_json.write_text(_OBSIDIAN_APP_JSON, encoding="utf-8")

    rebuild_tag_index(vault_path)

    return {
        "folders_created": len(folders_created),
        "index_files_created": len(folders_created) + 1,
        "vault_path": str(vault),
    }


def write_entities(entities: list[Entity], vault_path: str) -> dict:
    """Write or merge entity files into the vault. Returns a summary."""
    vault = Path(vault_path)
    created = []
    updated = []
    conflicts = []

    for entity in entities:
        safe_name = _safe_filename(entity.name)
        target_dir = vault / entity.vault_path
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / f"{safe_name}.md"

        if not target_file.exists():
            target_file.write_text(entity.content, encoding="utf-8")
            created.append(str(target_file.relative_to(vault)))
        else:
            conflict = _merge_entity(target_file, entity)
            updated.append(str(target_file.relative_to(vault)))
            if conflict:
                conflicts.append(conflict)

    rebuild_tag_index(vault_path)

    return {
        "files_created": created,
        "files_updated": updated,
        "conflicts_detected": conflicts,
        "entities_processed": len(entities),
    }


def _safe_filename(name: str) -> str:
    name = name.strip()
    name = re.sub(r'[\\/*?:"<>|]', "-", name)
    name = re.sub(r"\s+", "-", name)
    return name[:120]


def _merge_entity(target_file: Path, new_entity: Entity) -> str | None:
    existing = target_file.read_text(encoding="utf-8")
    source_note = f"\n\n---\n## Source supplémentaire\n- Livre: `{new_entity.source_book}` (chunk `{new_entity.chunk_id}`)\n"

    conflict = _detect_contradiction(existing, new_entity.content, new_entity.name)

    if source_note.strip() not in existing:
        merged = existing.rstrip() + source_note
        target_file.write_text(merged, encoding="utf-8")

    return conflict


def _detect_contradiction(existing: str, new_content: str, name: str) -> str | None:
    key_patterns = [
        re.compile(r"\|\s*FOR\s*\|\s*(\d+)", re.IGNORECASE),
        re.compile(r"\|\s*PV\s*\|\s*(\d+)", re.IGNORECASE),
        re.compile(r"coût:\s*(\d+)", re.IGNORECASE),
        re.compile(r"dégâts?:\s*(\d+[dD]\d+)", re.IGNORECASE),
    ]
    for pattern in key_patterns:
        old = pattern.search(existing)
        new = pattern.search(new_content)
        if old and new and old.group(1) != new.group(1):
            return f"{name}: valeur '{pattern.pattern}' diffère — ancien={old.group(1)}, nouveau={new.group(1)}"
    return None


def rebuild_tag_index(vault_path: str) -> dict:
    """Scan the vault and rebuild a central index of tags."""
    vault = Path(vault_path)
    tag_dir = vault / "09-Tags"
    tag_dir.mkdir(parents=True, exist_ok=True)

    tag_map: dict[str, list[str]] = {}
    for note in _iter_markdown_files(vault):
        raw_tags = _extract_tags_from_note(note)
        if not raw_tags:
            continue

        link = _to_obsidian_link(note.relative_to(vault))
        for tag in raw_tags:
            tag_map.setdefault(tag, []).append(link)

    for links in tag_map.values():
        links.sort(key=str.casefold)

    index_file = tag_dir / "INDEX.md"
    index_file.write_text(_render_tag_index(tag_map), encoding="utf-8")
    _ensure_root_index_has_tag_link(vault / "INDEX.md")

    return {
        "tags_indexed": len(tag_map),
        "index_path": str(index_file),
    }


def _iter_markdown_files(vault: Path):
    for note in sorted(vault.rglob("*.md")):
        if ".obsidian" in note.parts:
            continue
        if "09-Tags" in note.parts:
            continue
        yield note


def _extract_tags_from_note(note: Path) -> list[str]:
    content = note.read_text(encoding="utf-8")
    match = re.search(r"^tags:\s*\[(?P<tags>[^\]]*)\]\s*$", content, re.MULTILINE | re.IGNORECASE)
    if not match:
        return []

    tags = []
    for raw_tag in match.group("tags").split(","):
        tag = raw_tag.strip().strip("'\"")
        if not tag:
            continue
        if not tag.startswith("#"):
            tag = f"#{tag}"
        tags.append(tag)
    return sorted(set(tags), key=str.casefold)


def _render_tag_index(tag_map: dict[str, list[str]]) -> str:
    summary_rows = ["| _Aucun tag détecté_ | 0 |"]
    sections = []

    if tag_map:
        summary_rows = [
            f"| {tag} | {len(links)} |"
            for tag, links in sorted(tag_map.items(), key=lambda item: item[0].casefold())
        ]
        for tag, links in sorted(tag_map.items(), key=lambda item: item[0].casefold()):
            label = tag.removeprefix("#") or tag
            sections.extend([
                "",
                f"## {label}",
                "",
                f"Tag Obsidian : {tag}",
                f"Occurrences : {len(links)}",
                f"Notes : {', '.join(links)}",
            ])

    return _TAG_INDEX_HEADER.format(summary_rows="\n".join(summary_rows)) + "\n".join(sections) + "\n"


def _to_obsidian_link(relative_note: Path) -> str:
    note_path = relative_note.as_posix()
    if note_path.endswith(".md"):
        note_path = note_path[:-3]
    return f"[[{note_path}]]"


def _ensure_root_index_has_tag_link(root_index: Path) -> None:
    if not root_index.exists():
        root_index.write_text(_ROOT_INDEX, encoding="utf-8")
        return

    content = root_index.read_text(encoding="utf-8")
    tag_link = "| [[09-Tags/INDEX\\|09 — Tags]] | Index global des tags du vault |"
    if tag_link in content:
        return

    marker = "## Sources analysées"
    if marker in content:
        content = content.replace(marker, f"{tag_link}\n\n{marker}", 1)
    else:
        content = content.rstrip() + f"\n\n{tag_link}\n"
    root_index.write_text(content, encoding="utf-8")
