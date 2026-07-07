"""Parse LLM markdown output into individual entities for Terre d'Arran."""

import re
from dataclasses import dataclass

_ENTITY_MARKER = re.compile(r"<!--\s*ENTITY:\s*([^>]+?)\s*-->")
_HEADING_RE = re.compile(r"^#\s*(?P<kind>[A-Za-zÀ-ÿ \-']+?)\s*:\s*(?P<name>.+?)\s*$", re.MULTILINE)
_TAGS_RE = re.compile(r"^tags:\s*\[(?P<tags>[^\]]+)\]\s*$", re.MULTILINE | re.IGNORECASE)

CATEGORY_TO_PATH: dict[str, str] = {
    "Regles/Personnage/Profils": "01-Regles/Personnage/Profils",
    "Regles/Personnage/Competences": "01-Regles/Personnage/Competences",
    "Regles/Personnage/Traits": "01-Regles/Personnage/Traits",
    "Regles/Mecanique": "01-Regles/Mecanique",
    "Lieux/Villes": "02-Lieux/Villes",
    "Lieux/Donjons": "02-Lieux/Donjons",
    "Lieux/Regions": "02-Lieux/Regions",
    "Lieux/Points-d-interet": "02-Lieux/Points-d-interet",
    "Factions": "03-Factions",
    "PNJ": "04-PNJ",
    "Bestiaire": "05-Bestiaire",
    "Equipement/Armes": "06-Equipement/Armes",
    "Equipement/Armures": "06-Equipement/Armures",
    "Equipement/Objets": "06-Equipement/Objets",
    "Magie/Sorts": "07-Magie/Sorts",
    "Magie/Rituels": "07-Magie/Rituels",
    "Magie/Domaines": "07-Magie/Domaines",
    "Tables": "08-Tables",
    "INDEX": "INDEX",
}


@dataclass
class Entity:
    category: str
    name: str
    content: str
    vault_path: str
    chunk_id: str = ""
    source_book: str = ""


def parse_entities(markdown: str, chunk_id: str = "") -> list[Entity]:
    """Split markdown on ENTITY markers and return Entity objects."""
    parts = _ENTITY_MARKER.split(markdown)

    entities: list[Entity] = []
    i = 1
    while i < len(parts) - 1:
        raw_path = parts[i].strip()
        content = parts[i + 1].strip()
        i += 2

        if not content:
            continue

        category, name = _split_path(raw_path)
        vault_path = _resolve_vault_path(category)
        book_id = chunk_id.split("_")[0] if chunk_id else ""

        entities.append(Entity(
            category=category,
            name=name,
            content=content,
            vault_path=vault_path,
            chunk_id=chunk_id,
            source_book=book_id,
        ))

    if entities:
        return entities

    fallback = _parse_single_entity(markdown, chunk_id)
    return [fallback] if fallback else []


def _parse_single_entity(markdown: str, chunk_id: str = "") -> Entity | None:
    heading = _HEADING_RE.search(markdown)
    if not heading:
        return None

    kind = heading.group("kind").strip().lower()
    name = heading.group("name").strip().strip('"')
    tags = _extract_tags(markdown)
    category = _infer_category(kind, tags)
    if not category:
        return None

    vault_path = _resolve_vault_path(category)
    book_id = chunk_id.split("_")[0] if chunk_id else ""
    return Entity(
        category=category,
        name=name,
        content=markdown.strip(),
        vault_path=vault_path,
        chunk_id=chunk_id,
        source_book=book_id,
    )


def _extract_tags(markdown: str) -> set[str]:
    match = _TAGS_RE.search(markdown)
    if not match:
        return set()
    raw_tags = match.group("tags")
    return {t.strip().strip("'\"") for t in raw_tags.split(",") if t.strip()}


def _infer_category(kind: str, tags: set[str]) -> str | None:
    tag_map = {
        "#profil": "Regles/Personnage/Profils",
        "#compétence": "Regles/Personnage/Competences",
        "#competence": "Regles/Personnage/Competences",
        "#trait": "Regles/Personnage/Traits",
        "#règle": "Regles/Mecanique",
        "#regle": "Regles/Mecanique",
        "#mécanique": "Regles/Mecanique",
        "#mecanique": "Regles/Mecanique",
        "#ville": "Lieux/Villes",
        "#lieu": "Lieux/Points-d-interet",
        "#donjon": "Lieux/Donjons",
        "#pnj": "PNJ",
        "#faction": "Factions",
        "#sort": "Magie/Sorts",
        "#domaine": "Magie/Domaines",
        "#rituel": "Magie/Rituels",
        "#créature": "Bestiaire",
        "#creature": "Bestiaire",
        "#objet": "Equipement/Objets",
        "#arme": "Equipement/Armes",
        "#armure": "Equipement/Armures",
        "#table": "Tables",
        "#index": "INDEX",
    }

    for tag, category in tag_map.items():
        if tag in tags:
            return category

    if "profil" in kind:
        return "Regles/Personnage/Profils"
    if "compétence" in kind or "competence" in kind:
        return "Regles/Personnage/Competences"
    if "trait" in kind:
        return "Regles/Personnage/Traits"
    if "règle" in kind or "regle" in kind or "mécan" in kind or "mecan" in kind:
        return "Regles/Mecanique"
    if "ville" in kind:
        return "Lieux/Villes"
    if "donjon" in kind or "site" in kind:
        return "Lieux/Donjons"
    if "pnj" in kind:
        return "PNJ"
    if "faction" in kind:
        return "Factions"
    if "sort" in kind:
        return "Magie/Sorts"
    if "domaine" in kind:
        return "Magie/Domaines"
    if "rituel" in kind:
        return "Magie/Rituels"
    if "créature" in kind or "creature" in kind or "monstre" in kind or "bestiaire" in kind:
        return "Bestiaire"
    if "objet" in kind or "arme" in kind or "armure" in kind:
        return "Equipement/Objets"
    if "table" in kind:
        return "Tables"
    if kind == "index":
        return "INDEX"
    return None


def _split_path(raw: str) -> tuple[str, str]:
    parts = raw.rsplit("/", 1)
    if len(parts) == 2:
        return parts[0], parts[1]
    return raw, raw


def _resolve_vault_path(category: str) -> str:
    if category in CATEGORY_TO_PATH:
        return CATEGORY_TO_PATH[category]

    for prefix, vault_dir in CATEGORY_TO_PATH.items():
        if category.startswith(prefix):
            suffix = category[len(prefix):]
            return vault_dir + suffix

    return category
