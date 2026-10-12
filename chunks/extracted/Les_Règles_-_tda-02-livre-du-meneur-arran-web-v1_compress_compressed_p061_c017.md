<!-- ENTITY: Regles/Mecanique/Niveau-de-creature -->
---
tags: [#règle, #mécanique, #bestiaire]
source: "Livre du Meneur, p. 61-66"
---

# Niveau de créature (NC)

## Résumé
Le NC indique la puissance d'un monstre et sert à vérifier si les créatures, et leur nombre, conviennent au niveau du scénario.

## Procédure
1. Lire le NC indiqué en tête du profil (exemple : le [[Dragon-originel]] d'illustration est NC 14).
2. Comparer ce NC, et le nombre de créatures, au niveau du scénario.
3. Pour construire une rencontre, se reporter à la fin du chapitre, partie « Pour les MJ inventifs : gérer les difficultés des rencontres » (p. 112 du livre).

## Exceptions et cas particuliers
- Le détail d'usage du NC pour équilibrer une rencontre n'est pas dans ce passage.

## Interactions avec d'autres règles
- Lié à : [[Taille-des-creatures]], [[Caracteristiques-des-creatures]]

## Aide-mémoire MJ
Le NC ne remplace pas la lecture du profil : taille, DEF, PV et capacités comptent autant que le chiffre.

<!-- ENTITY: Regles/Mecanique/Taille-des-creatures -->
---
tags: [#règle, #mécanique, #bestiaire]
source: "Livre du Meneur, p. 61-66"
---

# Taille des créatures

## Résumé
Sept catégories de taille, de minuscule à colossale. Si rien n'est précisé, la taille par défaut est moyenne.

## Procédure
1. Lire la taille du profil. À défaut d'indication, traiter la créature comme moyenne.
2. De nombreuses capacités de personnages ou de créatures ne s'appliquent qu'à certaines catégories.
3. Pour lancer une autre créature, elle doit être d'une catégorie de taille inférieure.

## Tableau de référence
| Taille | Exemples | Hauteur max. | Poids max. |
|--------|----------|--------------|------------|
| Minuscule | Souris, fée | 10 cm | 0,5 kg |
| Très petite | Chat, aigle | 50 cm | 5 kg |
| Petite | Gobelin, chien | 1 m | 50 kg |
| Moyenne | Humain, Orc, loup, léopard | 2 m | 200 kg |
| Grande | Guivre, Ogre, ours, tigre, taureau | 3 m | 2 t |
| Énorme | Géant, troll des glaces, dryade | 6 m | 10 t |
| Colossale | Dragon originel, dryade vengeresse, fléau | — | — |

Ordre croissant : minuscule, très petite, petite, moyenne, grande, énorme, colossale.

## Exceptions et cas particuliers
- Le dragon d'exemple est colossal.
- Hauteur et poids max. de la catégorie colossale ne sont pas chiffrés.

## Interactions avec d'autres règles
- Lié à : [[Niveau-de-creature]], [[Scores-de-combat-des-creatures]]

## Aide-mémoire MJ
La taille change ce qu'une capacité peut viser, et elle justifie en partie la DEF élevée des très grandes créatures.

<!-- ENTITY: Regles/Mecanique/Caracteristiques-des-creatures -->
---
tags: [#règle, #mécanique, #bestiaire]
source: "Livre du Meneur, p. 61-66"
---

# Caractéristiques des créatures

## Résumé
Un profil de créature donne toujours le modificateur de caractéristique, jamais le score brut.

## Procédure
1. Lire les six modificateurs : FOR, DEX, CON, INT, SAG, CHA.
2. Un astérisque après la valeur signale une caractéristique supérieure : la créature lance deux d20 et le MJ garde le meilleur.
3. Au-delà des modificateurs usuels, utiliser le tableau des caractéristiques très élevées.

## Tableau de référence
Exemple : un dragon (p. 72) a un Mod. de FOR de +12, et non un score de FOR de 34.

| Carac. | 22 | 24 | 26 | 28 | 30 | 32 | 34 | 36 | 38 | 40 | 41 | 42 | 43 | 44 | 45 |
|--------|----|----|----|----|----|----|----|----|----|----|----|----|----|----|-----|
| Bonus | +6 | +7 | +8 | +9 | +10 | +11 | +12 | +13 | +14 | +15 | +16 | +17 | +18 | +19 | +20 |

## Exceptions et cas particuliers
- Caractéristique supérieure : deux d20, garder le meilleur. Beaucoup d'animaux ont CON (survie) et SAG (perception) en caractéristiques supérieures. Le dragon d'exemple a une DEX supérieure.
- Les créatures ont quelques caractéristiques en moins que les personnages, et quelques-unes en plus (NC, taille, parfois RD).

## Interactions avec d'autres règles
- Lié à : [[Etats-prejudiciables]], [[Tests-de-caractéristique]]

## Aide-mémoire MJ
Ne pas convertir le modificateur en score sauf si le texte le donne. L'astérisque change le dé du test, pas le modificateur lui-même.

<!-- ENTITY: Bestiaire/Dragon-originel -->
---
tags: [#créature, #bestiaire, #dragon]
type: "Dragon"
nc: "14"
habitat: "Variable ; parfois lié à un élément (glace, roche, bois)"
source: "Livre du Meneur, p. 61-66"
---

# Créature : Dragon originel

## Description
Dragons rares, grands, massifs et intelligents. Magie subtile pour s'immiscer dans l'esprit des créatures pensantes, communiquer ou influencer. L'apparence varie : certains sont liés à un élément naturel (glace, roche, bois), d'autres sont simplement immenses et majestueux.

> *Incertain:* ce bloc est l'exemple du mode d'emploi. Des capacités et la suite de la voie sont omises dans le texte (passages « […] »).

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 14 |
| Taille | Colossale |
| FOR | +12 |
| DEX | +2* |
| CON | +12 |
| INT | +4 |
| SAG | +4 |
| CHA | +4 |
| DEF | 28 |
| PV | 180 |
| Init. | 15 |
| RD | 3 |

\* DEX supérieure : deux d20, garder le meilleur.

## Attaques
| Attaque | Bonus | Dégâts | Effet spécial |
|---------|-------|--------|---------------|
| Morsure et griffes | +22 | 4d6+16 | — |
| Attaque magique | +18 | — | Distincte de l'attaque principale |
| Souffle (L) | — | 6d6+30 | Cône 30 × 15 m |

## Capacités spéciales
- **Souffle enflammé (L)** : attaque de zone, toutes les créatures dans un cône de 30 m de long sur 15 m de large. Pas de test d'attaque. Dégâts 6d6+30. DM divisés par deux si la victime réussit un test de DEX difficulté 13. Ensuite, attendre 1d4 tours avant un nouveau souffle.
- **Voie de l'envoûtement, rang 5** (Livre du joueur, p. 134).
  - 1. Injonction* : ordre simple à une cible, contre un test d'attaque magique opposé.

> *Incertain:* les autres capacités et les rangs 2 à 5 de la voie ne figurent pas dans cet exemple.

## Tactiques
Le souffle et la morsure sont deux attaques distinctes dans le mode d'emploi ; le détail d'usage au même tour est développé avec la règle des attaques de créatures.

## Régions associées
- Terres d'Arran (créatures très rares)
