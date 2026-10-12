#!/usr/bin/env python3
"""Generate one Obsidian note per named competence from the TdA rulebooks."""

from pathlib import Path

OUT = Path("/Users/Shared/code/JDR/jdr-terre-d-arran/obsidian/01-Regles/Competences")

JET = "`d20 + Mod. de Carac. ≥ difficulté`"
CRIT = "Pas de palier chiffré propre à cette compétence. Un 20 naturel est une [[Réussite critique]] : l'action réussit et le joueur peut proposer un avantage supplémentaire (veto du MJ). Un 1 naturel est un [[Échec critique]]."
BASE = f"Le MJ fixe la difficulté, puis le joueur lance {JET}. Bonus/malus de situation et bonus de capacité s'ajoutent. Voir [[Résolution des tests]] et [[Tests de caractéristique]]."

FOOTER_LJ99 = """---
## Source supplémentaire
- Livre: `Les Règles - TdA` (chunk `Les Règles - TdA_LivretJoueur_compressed_p097_c025`)
"""

FOOTER_LJ41 = """---
## Source supplémentaire
- Livre: `Les Règles - TdA` (chunk `Les Règles - TdA_LivretJoueur_compressed_p043_c013`)
"""

FOOTER_BOTH = """---
## Source supplémentaire
- Livre: `Les Règles - TdA` (chunk `Les Règles - TdA_LivretJoueur_compressed_p043_c013`)
- Livre: `Les Règles - TdA` (chunk `Les Règles - TdA_LivretJoueur_compressed_p097_c025`)
"""


def note(
    filename: str,
    title: str,
    carac: str,
    aliases: list[str],
    source: str,
    description: str,
    utilisation: str,
    situations: list[str],
    interactions: list[str],
    extra_sections: str = "",
    footer: str = FOOTER_LJ99,
    opposition: str | None = None,
) -> tuple[str, str]:
    alias_yaml = ", ".join(f'"{a}"' for a in aliases)
    sits = "\n".join(f"- {s}" for s in situations)
    inter = "\n".join(f"- {i}" for i in interactions)
    opp = ""
    if opposition:
        opp = f"\n## Opposition\n{opposition}\n"
    content = f"""---
tags: [#compétence, #règle]
caractéristique: "{carac}"
aliases: [{alias_yaml}]
source: "{source}"
---

# Compétence : {title}

## Caractéristique associée
{carac} — voir [[Caractéristiques]]

## Description
{description}

## Utilisation de base
{utilisation}
{opp}
## Réussites supplémentaires
{CRIT}

## Situations typiques
{sits}

## Interactions
{inter}
{extra_sections}
{footer}"""
    return filename, content.strip() + "\n"


NOTES: list[tuple[str, str]] = []

# --- Exemples officiels Livret Joueur p. 99 ---
NOTES.append(note(
    "Acrobatie.md",
    "Acrobatie",
    "DEX",
    ["Acrobatie", "Acrobaties"],
    "Livret Joueur, p. 41, 99",
    "Champ d'application de la DEX : agilité, réflexes et adresse du personnage quand il fait des acrobaties.",
    BASE,
    [
        "Traverser une surface étroite, un pont instable ou un gréement.",
        "Enchaîner un déplacement risqué (bascule, roulade, réception).",
        "Complète [[Équilibre]] quand le MJ demande un test d'agilité globale.",
    ],
    [
        "Lié à : [[Équilibre]], [[Sauter]], [[Escalade]], [[Équilibre parfait]]",
        "Règles : [[Résolution des tests]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Baratiner.md",
    "Baratiner",
    "CHA",
    ["Baratiner"],
    "Livret Joueur, p. 99",
    "Test de CHA pour duper, enjôler ou faire avaler une version arrangée des faits, sans forcément masquer un mensonge élaboré.",
    BASE,
    [
        "Faire parler un garde, un marchand ou un passant.",
        "Détourner l'attention pendant qu'un autre PJ agit.",
    ],
    [
        "Lié à : [[Bluffer]], [[Convaincre]], [[Négocier]]",
        "Règles : [[Résolution des tests]], [[Test d'opposition]]",
    ],
))

NOTES.append(note(
    "Bluffer.md",
    "Bluffer",
    "CHA",
    ["Bluffer", "Mentir/bluffer"],
    "Livret Joueur, p. 41, 99",
    "Champ d'application du CHA : bluffer et mentir. En opposition, le livre oppose CHA (menteur) à INT (cible).",
    BASE,
    [
        "Faire passer une fausse identité ou un prétexte.",
        "Cacher une intention hostile ou un objet.",
        "Poker menteur social : la cible cherche la faille.",
    ],
    [
        "Lié à : [[Baratiner]], [[Convaincre]], [[Mentir]] (même opposition CHA vs INT)",
        "Règles : [[Test d'opposition]]",
    ],
    opposition="Mentir / bluffer : **CHA contre INT**. Le plus haut résultat l'emporte. Une [[Réussite critique]] d'un seul côté gagne quoi qu'il arrive.",
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Connaissance.md",
    "Connaissance",
    "INT",
    ["Connaissance", "Savoir", "Chercher une information"],
    "Livret Joueur, p. 41, 99",
    "Champ d'application de l'INT : raisonner, comprendre, connaître, apprendre, se souvenir, chercher et trouver une information (dans un livre par exemple).",
    f"{BASE}\nPour une recherche longue (bibliothèque, archives), le MJ peut autoriser [[Prendre 10 ou 20]].",
    [
        "Identifier une créature, un symbole, un peuple ou un artefact.",
        "Se souvenir d'un fait d'histoire, de magie ou de géographie.",
        "Chercher un renseignement dans une bibliothèque (exemple officiel de [[Prendre 10 ou 20]]).",
    ],
    [
        "Lié à : [[Observer]], [[Pister]]",
        "Règles : [[Prendre 10 ou 20]], [[Résolution des tests]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Crocheter.md",
    "Crocheter",
    "DEX",
    ["Crocheter"],
    "Livret Joueur, p. 41, 99, 100",
    "Champ d'application de la DEX : crocheter une serrure. Action longue et complexe : le MJ peut autoriser [[Prendre 10 ou 20]].",
    f"{BASE}\nSans outil, le PJ est en général impuissant (exemple du [[Manoir du Maester]]). Un clou + un fil de fer suffisent pour une serrure simple.",
    [
        "Serrure simple : DEX difficulté 10 (Captifs, §04) — échec : succès mais −1 PV.",
        "Serrure délicate : DEX difficulté 15 (Captifs, §09) — 3 échecs grippent la serrure ; chaque échec note le mot-clef « Bruit ».",
        "Serrure standard : DEX difficulté 10 (Captifs, §11) — 2 échecs la grippent.",
        "Le bonus [[Doigts agiles]] de Vamuni s'applique aux tests de crochetage.",
    ],
    [
        "Lié à : [[Chaparder]], [[Doigts agiles]], [[Crochetage]]",
        "Équipement : [[Outils de crochetage]], [[Clou]], [[Fil-de-fer]]",
        "Règles : [[Prendre 10 ou 20]], [[Mots-clefs d'aventure]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Chercher-un-piège.md",
    "Chercher un piège",
    "INT",
    ["Chercher un piège", "Chercher un piege"],
    "Livret Joueur, p. 99",
    "Recherche **active** d'un piège : on utilise l'INT, par opposition à [[Détecter un piège]] (SAG, passif).",
    BASE,
    [
        "Fouiller une porte, un coffre, un passage ou un mécanisme avant de l'ouvrir.",
        "Le MJ demande ce test quand le PJ passe du temps à inspecter.",
    ],
    [
        "Lié à : [[Détecter un piège]], [[Désamorcer un piège]], [[Observer]]",
        "Règles : [[Prendre 10 ou 20]] (recherche d'indices)",
    ],
))

NOTES.append(note(
    "Détecter-un-piège.md",
    "Détecter un piège",
    "SAG",
    [
        "Détecter un piège",
        "Détecter une embuscade",
        "Détecter un piège ou une embuscade",
        "Detecter un piege",
    ],
    "Livret Joueur, p. 99, 101",
    "Perception **passive** : détecter un piège ou une embuscade. Le livre oppose ce test à [[Chercher un piège]] (INT, recherche active).",
    f"{BASE}\nPour une embuscade de combat, voir [[Surprise]] : chaque cible fait un test de SAG de difficulté `[10 + Mod. de DEX du plus faible des assaillants]`. Un bonus de discrétion des assaillants s'ajoute à la difficulté.",
    [
        "Sentir qu'un passage, un coffre ou un camp est piégé sans fouiller.",
        "Repérer une embuscade (forêt, ~10 m : base officielle, ajustable).",
        "Échec au test de surprise : surpris au premier tour.",
    ],
    [
        "Lié à : [[Chercher un piège]], [[Observer]], [[Se cacher]], [[Surprise]], [[Embuscade]]",
        "Règles : [[États préjudiciables]]",
    ],
))

NOTES.append(note(
    "Désamorcer-un-piège.md",
    "Désamorcer un piège",
    "DEX",
    ["Désamorcer un piège", "Desamorcer un piege"],
    "Livret Joueur, p. 99",
    "Neutraliser un piège déjà trouvé : test de DEX.",
    BASE,
    [
        "Après un [[Chercher un piège]] ou [[Détecter un piège]] réussi.",
        "Mécanisme, fil, plaque, aiguille empoisonnée.",
    ],
    [
        "Lié à : [[Chercher un piège]], [[Détecter un piège]], [[Crocheter]]",
        "Règles : [[Résolution des tests]]",
    ],
))

NOTES.append(note(
    "Escalade.md",
    "Escalade",
    "FOR ou DEX",
    ["Escalade", "Grimper", "Escalader"],
    "Livret Joueur, p. 41, 99, 100",
    "Grimper une paroi. Le MJ choisit FOR ou DEX selon la prise (puissance vs agilité). Avec du matériel, le livre cite l'escalade comme exemple de [[Prendre 10 ou 20]].",
    BASE,
    [
        "Mur, falaise, gréement, façade.",
        "Grimper une paroi avec du matériel (prendre 10 / 20).",
        "Les Ogres du temple peuvent grimper les flancs d'un navire sans jet (capacité de créature, pas une règle générale de PJ).",
    ],
    [
        "Lié à : [[Acrobatie]], [[Sauter]], [[Équilibre]]",
        "Règles : [[Prendre 10 ou 20]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Intimider.md",
    "Intimider",
    "FOR ou CHA",
    ["Intimider", "Intimidation"],
    "Livret Joueur, p. 41, 99",
    "Imposer sa volonté par la peur. Le MJ choisit FOR (menace physique) ou CHA (présence, commandement). Les deux figurent dans les exemples officiels et dans le champ d'application du CHA.",
    BASE,
    [
        "Faire reculer, parler ou obéir un figurant.",
        "FOR : démonstration de puissance, bras de fer social.",
        "CHA : aura, rang, réputation.",
    ],
    [
        "Lié à : [[Convaincre]], [[Baratiner]], [[Bras de fer]]",
        "Règles : [[Résolution des tests]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Se-cacher.md",
    "Se cacher",
    "DEX",
    [
        "Se cacher",
        "Se déplacer en silence",
        "Discrétion",
        "Silence",
    ],
    "Livret Joueur, p. 41, 99",
    "Se cacher ou se déplacer en silence : test de DEX. Champ d'application DEX : « se déplacer en silence ».",
    f"{BASE}\nEn opposition, on passe plutôt par [[Passer inaperçu]] (DEX contre SAG).",
    [
        "Embuscade : chaque membre se cache (DEX 10 dans Captifs ; malus −2 par mot-clef « Bruit »). Tout le monde doit réussir.",
        "S'approcher sans être vu, rester en couverture.",
        "Les créatures avec un bonus de discrétion l'ajoutent à la difficulté de [[Surprise]] des cibles.",
    ],
    [
        "Lié à : [[Passer inaperçu]], [[Détecter un piège]], [[Embuscade]], [[Surprise]]",
        "Règles : [[Mots-clefs d'aventure]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Sauter.md",
    "Sauter",
    "DEX",
    ["Sauter", "Saut"],
    "Livret Joueur, p. 41, 99",
    "Sauter un fossé, un précipice, un abordage : test de DEX.",
    BASE,
    [
        "Exemple officiel de [[Réussite critique]] : sauter un précipice et atterrir debout.",
        "Aëlyn : saut d'abordage / équilibre, DEX difficulté 15, avec [[Équilibre parfait]] +5.",
    ],
    [
        "Lié à : [[Acrobatie]], [[Équilibre]], [[Escalade]], [[Équilibre parfait]]",
        "Règles : [[Réussite critique]], [[Tests de caractéristique]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Retenir-son-souffle.md",
    "Retenir son souffle",
    "CON",
    ["Retenir son souffle", "Apnée"],
    "Livret Joueur, p. 99",
    "Tenir sans respirer : test de CON.",
    BASE,
    [
        "Traversée sous l'eau, fumée, gaz, enfouissement.",
        "Complète les autres tests de CON (fatigue, privations, éléments) décrits dans [[Caractéristiques]].",
    ],
    [
        "Lié à : [[Course à pied]], [[Caractéristiques]]",
        "Règles : [[Résolution des tests]]",
    ],
))

# --- Oppositions nommées p. 99 ---
NOTES.append(note(
    "Bras-de-fer.md",
    "Bras de fer",
    "FOR",
    ["Bras de fer"],
    "Livret Joueur, p. 41, 99, 100",
    "Opposition de FOR contre FOR. Champ d'application FOR : « gagner un bras de fer ». Si l'enjeu le justifie, le MJ peut exiger une [[Série de tests]] (exemple : trois oppositions gagnées d'affilée).",
    "Chaque participant lance un test. Le plus haut résultat l'emporte. Voir [[Test d'opposition]].",
    [
        "Défi de taverne, épreuve de force, porter un battant.",
        "Série de trois tests consécutifs pour un enjeu dramatique.",
    ],
    [
        "Lié à : [[Immobiliser]], [[Intimider]]",
        "Règles : [[Test d'opposition]], [[Série de tests]]",
    ],
    opposition="**FOR contre FOR**.",
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Convaincre.md",
    "Convaincre",
    "CHA",
    ["Convaincre", "Persuader"],
    "Livret Joueur, p. 41, 99",
    "Faire changer d'avis par la persuasion. Champ d'application du CHA. En opposition : CHA contre CHA.",
    BASE,
    [
        "Aëlyn convainc [[Myonwae]] : CHA difficulté 10.",
        "Négociation d'égal à égal : opposition CHA / CHA.",
    ],
    [
        "Lié à : [[Baratiner]], [[Bluffer]], [[Négocier]], [[Intimider]]",
        "Règles : [[Test d'opposition]]",
    ],
    opposition="**CHA contre CHA**.",
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Course-à-pied.md",
    "Course à pied",
    "CON ou DEX",
    ["Course à pied", "Course", "Sprint", "Sprinter"],
    "Livret Joueur, p. 41, 99",
    "Poursuite ou course. Endurance : CON contre CON. Sprint : DEX contre DEX. La DEX cite aussi « sprinter » ; la CON « courir longtemps ».",
    "Opposition : chaque participant lance son test. Voir [[Test d'opposition]] et [[Règles de poursuite]].",
    [
        "Fuite, relais, poursuite en terrain ouvert.",
        "Tempête en mer : série de tests FOR ou DEX (exemple du livre, manœuvre de voiles — pas une course à pied, mais le même outil de série).",
    ],
    [
        "Lié à : [[Retenir son souffle]], [[Règles de poursuite]]",
        "Règles : [[Test d'opposition]], [[Série de tests]]",
    ],
    opposition="Endurance : **CON contre CON**. Sprint : **DEX contre DEX**.",
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Immobiliser.md",
    "Immobiliser",
    "FOR",
    ["Immobiliser", "Immobiliser quelqu'un"],
    "Livret Joueur, p. 41, 99",
    "Maîtriser un adversaire. Champ d'application FOR : « immobiliser un adversaire ». En opposition FOR contre FOR, **après une attaque au contact réussie**.",
    "1. Réussir un test d'attaque au contact. 2. Opposition FOR / FOR. Voir [[Test d'opposition]] et [[Résolution des attaques]].",
    [
        "Plaquer, maintenir au sol, empêcher de fuir ou de lancer un sort.",
        "Préalable obligatoire : attaque au contact réussie.",
    ],
    [
        "Lié à : [[Bras de fer]], [[Ligoter]]",
        "Règles : [[Test d'opposition]], [[Résolution des attaques]]",
    ],
    opposition="**FOR contre FOR**, après attaque au contact réussie.",
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Jouer-aux-cartes.md",
    "Jouer aux cartes",
    "INT",
    ["Jouer aux cartes", "Cartes"],
    "Livret Joueur, p. 99",
    "Jeu d'argent ou d'adresse mentale : opposition d'INT.",
    "Opposition INT / INT. Un bluff autour de la table peut plutôt appeler [[Bluffer]] (CHA contre INT).",
    [
        "Taverne, salon, enjeu d'argent ou d'information.",
    ],
    [
        "Lié à : [[Bluffer]], [[Connaissance]]",
        "Règles : [[Test d'opposition]]",
    ],
    opposition="**INT contre INT**.",
))

NOTES.append(note(
    "Ligoter.md",
    "Ligoter",
    "DEX",
    ["Ligoter", "Ligoter un prisonnier"],
    "Livret Joueur, p. 99",
    "Attacher un prisonnier : opposition de DEX (adresse de celui qui ligote contre souplesse / contorsion de la cible).",
    "Opposition DEX / DEX. Voir [[Test d'opposition]].",
    [
        "Après un combat, avant un transport de captif.",
        "Complète [[Immobiliser]] (FOR) : l'un plaque, l'autre attache.",
    ],
    [
        "Lié à : [[Immobiliser]], [[Crocheter]]",
        "Règles : [[Test d'opposition]]",
    ],
    opposition="**DEX contre DEX**.",
))

NOTES.append(note(
    "Passer-inaperçu.md",
    "Passer inaperçu",
    "DEX",
    ["Passer inaperçu"],
    "Livret Joueur, p. 99",
    "Se faufiler sous le regard d'une sentinelle : opposition DEX (furtif) contre SAG (observateur).",
    "Opposition. Voir [[Test d'opposition]]. Pour se cacher sans observateur actif, utiliser [[Se cacher]].",
    [
        "Traverser une cour, un camp, une salle de garde.",
        "Complète [[Se cacher]] (test simple) et [[Détecter un piège]] / [[Observer]] côté sentinelle.",
    ],
    [
        "Lié à : [[Se cacher]], [[Observer]], [[Détecter un piège]]",
        "Règles : [[Test d'opposition]]",
    ],
    opposition="**DEX contre SAG**.",
))

NOTES.append(note(
    "Mentir.md",
    "Mentir",
    "CHA",
    ["Mentir"],
    "Livret Joueur, p. 41, 99",
    "Alias de [[Bluffer]]. Le livre groupe « mentir / bluffer » en opposition CHA contre INT, et cite « bluffer, mentir » dans le champ d'application du CHA.",
    "Utiliser [[Bluffer]].",
    [
        "Voir [[Bluffer]].",
    ],
    [
        "Redirige vers : [[Bluffer]]",
    ],
    opposition="**CHA contre INT** — détail dans [[Bluffer]].",
    footer=FOOTER_BOTH,
))

# --- Champs d'application Carac. p. 41 absents de la liste p. 99 ---
NOTES.append(note(
    "Équilibre.md",
    "Équilibre",
    "DEX",
    ["Équilibre", "Equilibre", "Tenir en équilibre"],
    "Livret Joueur, p. 41",
    "Tenir en équilibre : champ d'application de la DEX, distinct des acrobaties dans la liste officielle. Le trait [[Équilibre parfait]] donne +5 à ces tests et permet de se relever en action gratuite.",
    BASE,
    [
        "Pont de navire, corniche, gréement, terrain instable.",
        "Aëlyn : saut d'abordage / équilibre DEX 15, +2 DEX +5 [[Équilibre parfait]].",
    ],
    [
        "Lié à : [[Acrobatie]], [[Sauter]], [[Équilibre parfait]], [[Voie culturelle des Elfes bleus]]",
        "Règles : [[Tests de caractéristique]]",
    ],
    footer=FOOTER_LJ41,
))

NOTES.append(note(
    "Chaparder.md",
    "Chaparder",
    "DEX",
    ["Chaparder"],
    "Livret Joueur, p. 41",
    "Chaparder : champ d'application de la DEX (adresse des mains). Non listé dans les exemples p. 99, mais nommé dans la description de la DEX.",
    BASE,
    [
        "Couper une bourse, glisser un objet, fouiller une poche.",
        "Le MJ peut opposer DEX à SAG si la cible est attentive (comme [[Passer inaperçu]]).",
    ],
    [
        "Lié à : [[Crocheter]], [[Se cacher]], [[Doigts agiles]]",
        "Profils typiques : [[Voleur]], [[Escroc]]",
        "> *Déduction:* l'opposition DEX / SAG n'est pas écrite pour le chapardage ; le livre la donne pour « passer inaperçu ».",
    ],
    footer=FOOTER_LJ41,
))

NOTES.append(note(
    "Pister.md",
    "Pister",
    "SAG",
    ["Pister", "Pistage", "Suivre une piste"],
    "Livret Joueur, p. 41, 99",
    "Pister : champ d'application de la SAG (observer, détecter, pister). Exemple officiel de [[Réussite critique]] : repérer des traces et en déduire le nombre de personnes dans le groupe pisté (test de SAG).",
    BASE,
    [
        "Suivre des traces au sol, dans la neige, en forêt.",
        "Critique : en plus de réussir, déterminer l'effectif du groupe.",
        "Profil [[Pisteur]] (Elfes blancs) : vocation narrative, pas un bonus chiffré automatique.",
    ],
    [
        "Lié à : [[Observer]], [[Connaissance]], [[Pisteur]]",
        "Règles : [[Réussite critique]]",
    ],
    footer=FOOTER_BOTH,
))

NOTES.append(note(
    "Négocier.md",
    "Négocier",
    "CHA",
    ["Négocier", "Negocier", "Négociation"],
    "Livret Joueur, p. 41",
    "Négocier : champ d'application du CHA (persuasion, présence). Distinct de [[Convaincre]] (exemple p. 99) et de [[Baratiner]].",
    BASE,
    [
        "Prix, rançon, sauf-conduit, alliance.",
        "Le MJ peut passer en [[Test d'opposition]] CHA / CHA si l'autre partie marchande vraiment.",
    ],
    [
        "Lié à : [[Convaincre]], [[Baratiner]], [[Intimider]]",
        "Profils typiques : [[Marchand]], [[Courtisan]], [[Noble]]",
    ],
    footer=FOOTER_LJ41,
))

NOTES.append(note(
    "Séduire.md",
    "Séduire",
    "CHA",
    ["Séduire", "Seduire", "Séduction"],
    "Livret Joueur, p. 41",
    "Séduire : champ d'application du CHA, listé avec bluffer, mentir, négocier, intimider, convaincre.",
    BASE,
    [
        "Charme, cour, taverne, obtenir un service par l'attrait personnel.",
    ],
    [
        "Lié à : [[Convaincre]], [[Baratiner]], [[Bluffer]]",
        "Règles : [[Résolution des tests]]",
    ],
    footer=FOOTER_LJ41,
))

NOTES.append(note(
    "Observer.md",
    "Observer",
    "SAG",
    ["Observer", "Entendre", "Repérer"],
    "Livret Joueur, p. 41",
    "Observer, entendre, détecter, repérer : champ d'application de la SAG (volonté, intuition, perception). Pour un piège ou une embuscade, préférer [[Détecter un piège]] ; pour une piste, [[Pister]].",
    BASE,
    [
        "Écouter à une porte, scruter l'obscurité, sentir que « quelque chose cloche ».",
        "Les animaux ont souvent SAG (perception) en caractéristique supérieure (deux d20, meilleur résultat) — Livre du Meneur, mode d'emploi des créatures.",
    ],
    [
        "Lié à : [[Détecter un piège]], [[Pister]], [[Passer inaperçu]]",
        "Règles : [[Résolution des tests]]",
    ],
    extra_sections="""
## Notes MJ
Le Livre du Meneur parle aussi de « tests de Carac. ou de compétence » pour les PNJ. Ils n'ont pas toujours de bonus de compétence : le **bonus universel** (selon le NC) peut s'ajouter au Mod. de Carac. si le MJ le juge pertinent.
""",
    footer="""---
## Source supplémentaire
- Livre: `Les Règles - TdA` (chunk `Les Règles - TdA_LivretJoueur_compressed_p043_c013`)
- Livre: `Les Règles - tda-02-livre-du-meneur-arran-web-v1_compress_compressed` (chunk `Les Règles - tda-02-livre-du-meneur-arran-web-v1_compress_compressed_p119_c031`)
""",
))


INDEX = """---
tags: [#index]
---

# Index : Compétences

Terre d'Arran n'a pas de liste de compétences chiffrées à la D&D. Un test est toujours `d20 + Mod. de Carac. ≥ difficulté`. Les notes ci-dessous sont les **actions nommées** du Livret Joueur (exemples p. 99 et champs d'application p. 41), une par fichier pour les liens `[[Acrobatie]]`, `[[Crocheter]]`, etc.

Procédure générale : [[Résolution des tests]] · [[Tests de caractéristique]] · [[Test d'opposition]] · [[Prendre 10 ou 20]]

Les PNJ n'ont pas toujours de bonus de compétence : le Livre du Meneur autorise le **bonus universel** (selon le NC) sur les tests de Carac. ou de compétence jugés pertinents.

## Exemples officiels (Livret Joueur, p. 99)

| Compétence | Carac. | Description courte |
|------------|--------|--------------------|
| [[Acrobatie]] | DEX | Acrobaties, agilité |
| [[Baratiner]] | CHA | Enjôler, faire parler |
| [[Bluffer]] | CHA | Bluff ; opposition CHA vs INT avec [[Mentir]] |
| [[Connaissance]] | INT | Savoir, mémoire, recherche |
| [[Crocheter]] | DEX | Serrures ; [[Prendre 10 ou 20]] |
| [[Chercher un piège]] | INT | Recherche **active** d'un piège |
| [[Détecter un piège]] | SAG | Piège / embuscade **passif** |
| [[Désamorcer un piège]] | DEX | Neutraliser un piège trouvé |
| [[Escalade]] | FOR ou DEX | Grimper ; [[Prendre 10 ou 20]] avec matériel |
| [[Intimider]] | FOR ou CHA | Menace physique ou présence |
| [[Se cacher]] | DEX | Cachette et déplacement silencieux |
| [[Sauter]] | DEX | Saut, abordage |
| [[Retenir son souffle]] | CON | Apnée, fumée, gaz |

## Tests d'opposition nommés (p. 99)

| Compétence | Opposition |
|------------|------------|
| [[Bras de fer]] | FOR vs FOR |
| [[Convaincre]] | CHA vs CHA |
| [[Course à pied]] | CON vs CON (endurance) ou DEX vs DEX (sprint) |
| [[Immobiliser]] | FOR vs FOR (après attaque au contact) |
| [[Jouer aux cartes]] | INT vs INT |
| [[Ligoter]] | DEX vs DEX |
| [[Mentir]] / [[Bluffer]] | CHA vs INT |
| [[Passer inaperçu]] | DEX vs SAG |

## Autres champs d'application (p. 41)

| Compétence | Carac. | Description courte |
|------------|--------|--------------------|
| [[Équilibre]] | DEX | Tenir en équilibre ; +5 si [[Équilibre parfait]] |
| [[Chaparder]] | DEX | Vol à la tire |
| [[Observer]] | SAG | Voir, entendre, repérer |
| [[Pister]] | SAG | Suivre des traces |
| [[Négocier]] | CHA | Marchander, traiter |
| [[Séduire]] | CHA | Charme, attraction |

## Par caractéristique

- **FOR** — [[Bras de fer]], [[Escalade]], [[Immobiliser]], [[Intimider]]
- **DEX** — [[Acrobatie]], [[Chaparder]], [[Crocheter]], [[Désamorcer un piège]], [[Escalade]], [[Équilibre]], [[Ligoter]], [[Passer inaperçu]], [[Sauter]], [[Se cacher]], [[Course à pied]]
- **CON** — [[Retenir son souffle]], [[Course à pied]]
- **INT** — [[Chercher un piège]], [[Connaissance]], [[Jouer aux cartes]]
- **SAG** — [[Détecter un piège]], [[Observer]], [[Pister]]
- **CHA** — [[Baratiner]], [[Bluffer]], [[Convaincre]], [[Intimider]], [[Mentir]], [[Négocier]], [[Séduire]]

## Sous-dossiers

Aucun.

## Liens rapides MJ

- [[Résolution des tests]]
- [[Test d'opposition]]
- [[Réussite critique]]
- [[PJ incompétent]] (malus d'équipement non maîtrisé, distinct des compétences ci-dessus)
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    written = []
    for filename, content in NOTES:
        path = OUT / filename
        path.write_text(content, encoding="utf-8")
        written.append(filename)
    (OUT / "INDEX.md").write_text(INDEX, encoding="utf-8")
    print(f"Wrote {len(written)} competence notes + INDEX in {OUT}")
    for name in written:
        print(" ", name)


if __name__ == "__main__":
    main()
