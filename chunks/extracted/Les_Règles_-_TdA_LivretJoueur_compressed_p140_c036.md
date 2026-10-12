<!-- ENTITY: Regles/Mecanique/Voie des sombres savoirs -->
---
tags: [#règle, #mécanique, #voie, #mystique]
source: "Livret Joueur, p. 140-144"
---

# Voie des sombres savoirs

## Résumé
Voie de sorts de sang, de malédiction et d'invocation d'un [[Démon]]. Plusieurs effets ignorent la [[Réduction des dommages|RD]] et ne touchent pas les créatures qui ne saignent pas.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Saignements* | Test d'attaque magique, portée 10 m. Le sang s'écoule de la bouche, du nez, des oreilles et des yeux. 1d6 DM par tour pendant [rang atteint dans la voie] tours. Ignore la RD. Au rang 4, les DM passent à 1d8. Avancée : la durée devient [rang + Mod. de SAG] tours. |
| 2 | Malédiction* | Test d'attaque magique, cible à moins de 20 m. La victime fait tous ses tests avec deux d20 et garde le plus faible. Le sort prend fin après trois tests ratés, sans limite de temps. Si elle peut lancer deux dés et garder le meilleur, elle n'en lance plus qu'un. Une seule cible à la fois. Avancée : jusqu'à [Mod. d'INT] cibles (minimum 1) ; le sort est lancé pour chacune. |
| 3 | Pacte sanglant* | Action gratuite : sacrifier 1d4 PV pour gagner aussitôt +3 sur un jet de d20 au choix, ou en DEF contre une attaque. Au rang 5, sacrifier 2d4 PV fait passer ce bonus à +5. |
| 4 | Hémorragie* | Test d'attaque magique, portée 10 m. La victime saigne à la moindre blessure : tous les DM des attaques sanglantes (arme blanche, griffe, saignement, etc.) augmentent de 1d6 pendant [5 + Mod. de SAG] tours. Ignore la RD. |
| 5 | Invocation d'un démon* | Une fois par combat, en sacrifiant 1d6 PV, le PJ invoque un [[Démon]] à son service pendant [5 + Mod. de SAG] tours. Au niveau 10, le démon peut attaquer deux fois par tour au prix d'une action limitée. |

## Exceptions et cas particuliers
Saignements et Hémorragie : les créatures qui ne saignent pas sont immunisées (non vivantes, goules, dryades).

## Interactions avec d'autres règles
- Lié à : [[Démon]], [[Réduction des dommages]], [[Goules]], [[Caractéristique supérieure]]

<!-- ENTITY: Bestiaire/Démon -->
---
tags: [#créature, #bestiaire, #démon]
type: "Démon"
habitat: "Invoqué par la [[Voie des sombres savoirs]]"
source: "Livret Joueur, p. 140-144"
---

# Créature : Démon

## Description
Serviteur invoqué une fois par combat (rang 5 de la [[Voie des sombres savoirs]]), au prix de 1d6 PV sacrifiés par le PJ. Grande silhouette noire d'environ 2,30 m, aux contours brumeux et indéterminés, aux yeux larges et écarlates. Il sert pendant [5 + Mod. de SAG] tours. FOR et CON sont des [[Caractéristique supérieure|caractéristiques supérieures]].

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| FOR | +5* |
| DEX | +2 |
| CON | +4* |
| INT | +2 |
| SAG | +2 |
| CHA | +0 |
| Init. | 16 |
| DEF | 17 |
| PV | niveau du PJ × 5 |
| Attaque au contact | niveau du PJ |
| DM | 1d8+5 |

## Attaques
| Attaque | Dégâts | Effet spécial |
|---------|--------|---------------|
| Contact | 1d8+5 | Au niveau 10 du PJ, deux attaques par tour au prix d'une action limitée |

## Capacités spéciales
- Les DM non magiques subis sont divisés par deux. Les sorts et les armes magiques infligent des DM normaux.
- Vol à une vitesse égale à un déplacement normal.

## Tactiques
Combattant volant au service du lanceur, pour la durée de l'invocation.

## Loot
Aucun : la créature est invoquée, pas abattue pour une prise.

<!-- ENTITY: Regles/Mecanique/Réduction des dommages -->
---
tags: [#règle, #mécanique, #combat]
source: "Livret Joueur, p. 140-144"
---

# Réduction des dommages

## Résumé
La RD est une valeur retranchée à tous les DM subis par la créature.

## Procédure
1. Lire la RD indiquée sur la créature (un nombre).
2. Retrancher cette valeur à tous les DM qu'elle subit.
3. Les PV perdus sont le reste.

## Tableau de référence
| Situation | Résultat |
|-----------|----------|
| RD 4 et 9 DM | 5 PV perdus (9 − 4) |

## Exceptions et cas particuliers
Certains effets ignorent la RD (Saignements et Hémorragie de la [[Voie des sombres savoirs]]). D'autres RD ne valent pas contre un type de dégâts (armes tranchantes et feu pour l'[[Arbre animé]]).

## Interactions avec d'autres règles
- Lié à : [[Résolution des DM]], [[Voie des sombres savoirs]], [[Arbre animé]]

<!-- ENTITY: Regles/Mecanique/Voie des armes lourdes -->
---
tags: [#règle, #mécanique, #voie, #prestige]
source: "Livret Joueur, p. 140-144"
---

# Voie des armes lourdes

## Résumé
Voie de prestige de la famille des combattants. Spécialisation des armes à deux mains.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Allonge | +1 en attaque et +5 en initiative avec une arme à deux mains. |
| 2 | Frappe massive (L) | Une attaque contre une cible. +1d6 DM en plus des DM classiques. Test opposé de FOR, sinon la cible est renversée. |
| 3 | Tenir à distance (L) | Ce tour, le PJ fait une action d'attaque et use de son allonge pour tenir les adversaires à distance. +5 en DEF contre les attaques de contact. |
| 4 | Attaque à outrance | Pénalité de −2 en DEF pour +1d6 DM, ou de −5 en DEF pour +2d6 DM. Ce bonus n'est pas multiplié en cas de critique. |
| 5 | Critique destructeur | Un critique avec une arme à deux mains donne +2d6 DM, en plus des effets du critique. |

## Interactions avec d'autres règles
- Lié à : [[Voies de prestige]], [[Réussite critique]], [[Tour de combat]]

<!-- ENTITY: Regles/Mecanique/Voie de la danse de guerre -->
---
tags: [#règle, #mécanique, #voie, #prestige]
source: "Livret Joueur, p. 140-144"
---

# Voie de la danse de guerre

## Résumé
Voie de prestige de la famille des combattants. Style fluide, traditionnellement pratiqué par les Sylvains et certains combattants orcs.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Pirouette | +2 en DEF. +5 à tous les tests de danse et d'[[Acrobatie\|acrobatie]]. |
| 2 | Vent des lames | Avec une arme de guerre ou une arme d'hast, le Mod. de DEX remplace le Mod. de FOR, au choix en attaque au contact ou aux DM, mais pas les deux. |
| 3 | Attaque en mouvement | À chaque action limitée, le PJ peut en plus se déplacer de 10 m, avant ou après. |
| 4 | Danse de lames (L) | Action limitée : transe pour le reste du combat. +2 en attaque et en DEF, et une attaque gratuite supplémentaire à chaque tour, avec un d12 au lieu du d20. Le PJ peut y mettre fin quand il veut, mais ne peut pas recommencer avant le prochain combat. S'il subit les DM d'une attaque critique, la transe s'arrête net. |
| 5 | Volte-face | Chaque tour où le PJ attaque une cible différente de celle du tour précédent : +2 en attaque et +1d6 DM. |

## Interactions avec d'autres règles
- Lié à : [[Voies de prestige]], [[Acrobatie]], [[Réussite critique]]
- Le livre nomme aussi l'état « Danse des lames ».

<!-- ENTITY: Regles/Mecanique/Voie du dogme de pierre -->
---
tags: [#règle, #mécanique, #voie, #prestige]
source: "Livret Joueur, p. 140-144"
---

# Voie du dogme de pierre

## Résumé
Voie de prestige de la famille des combattants, fréquente dans les tribus ogres et orques. Le combattant devient aussi difficile à bouger que la roche.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Indéracinable | Le PJ ne peut plus être renversé ni projeté contre son gré. +1 en DEF ; ce bonus passe à +2 au rang 3 de la voie. |
| 2 | Sens de la pierre | Le PJ sent toute créature en contact avec la pierre (sol ou murs) dans un rayon de 20 m, et situe précisément sa position, dans le noir ou si elle est invisible. Un adversaire en contact avec le sol ne peut plus l'approcher par surprise. |
| 3 | Frappe de la pierre | Sur un résultat de 1 au dé de DM d'une attaque de contact, ce résultat est remplacé par le maximum du dé (par exemple 6 sur un d6). |
| 4 | Attaque pétrifiante (L) | Attaque au contact à mains nues réussie. La cible teste CON difficulté [10 + rang dans la voie] ou reste incapable d'agir pendant 1d6 minutes. Pendant ce temps, elle retranche 5 à tous les DM subis. Si elle perd plus de 5 PV tant qu'elle est pétrifiée, l'effet prend fin. Une fois par combat et par créature. |
| 5 | Corps de pierre (L) | Le corps prend la texture de la pierre pendant [1d6 + Mod. de SAG] tours. Le PJ retranche 5 à tous les DM d'armes. Les attaques naturelles infligent 1 DM à l'assaillant. Une arme manufacturée se brise sur un 1 au dé de DM. Les armes traditionnelles ne se brisent pas. |

## Interactions avec d'autres règles
- Lié à : [[Voies de prestige]], [[Armes et armures traditionnelles]], [[Surprise]]

<!-- ENTITY: Regles/Mecanique/Voie de l'ordre ailé -->
---
tags: [#règle, #mécanique, #voie, #prestige]
source: "Livret Joueur, p. 140-144"
---

# Voie de l'ordre ailé

## Résumé
Voie de prestige de la famille des combattants. Ordres rares : le combattant ne fait qu'un avec une monture ailée.

## Choix initial
À l'acquisition du rang 1, le joueur choisit un ordre et une monture ailée. Ce choix est irréversible et fixe l'élément des capacités. Dragon : feu. Griffon : foudre. Aspic : poison.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Ordre de chevalerie | Le PJ rejoint un ordre ou un groupe de chevalerie comme apprenti. Il reçoit une monture volante, des insignes et une arme à une main sertie des symboles de l'ordre. Il obtient le rang 5 de la voie du combat monté. S'il possède déjà cette capacité, ou s'il l'obtient plus tard, il devient membre gradé : +5 à tous les tests de persuasion et d'intimidation, +10 s'il chevauche sa monture volante. |
| 2 | Arme élémentaire (L) | Selon l'ordre et la monture, l'arme est nimbée d'une aura pendant [5 + Mod. de SAG] tours et inflige +1d6 DM élémentaires. |
| 3 | Résistance élémentaire | Le PJ retranche 5 aux DM de son élément (RD feu pour les dragons, foudre pour les griffons, etc.). Cette réduction passe à 10 au rang 5 de la voie. |
| 4 | Monture puissante | La monture atteint sa pleine maturité. Profil : voir [[Monture de l'ordre ailé]]. |
| 5 | Souffle élémentaire | La monture, par son action d'attaque, fait un test d'attaque. Réussite : 4d6 DM élémentaires à la cible, et 2d6 DM élémentaires à toutes les cibles à moins de 3 m. Échec : l'ensemble des cibles ne subit que 1d6 DM. Portée 40 m. L'élément dépend de la monture (feu pour les dragons, glace pour les guivres, etc.). |

## Interactions avec d'autres règles
- Lié à : [[Voies de prestige]], [[Monture de l'ordre ailé]], [[Réduction des dommages]], [[Intimider]]

> *Incertain:* l'encadré du rang 1 cite dragon (feu), griffon (foudre) et aspic (poison). Le souffle du rang 5 cite aussi la glace des guivres, sans les placer dans la liste du choix initial.

<!-- ENTITY: Bestiaire/Monture de l'ordre ailé -->
---
tags: [#créature, #bestiaire, #monture]
type: "Animal"
habitat: "Monture du PJ ([[Voie de l'ordre ailé]])"
source: "Livret Joueur, p. 140-144"
---

# Créature : Monture de l'ordre ailé

## Description
Monture volante reçue au rang 1 de la [[Voie de l'ordre ailé]]. Le joueur choisit un ordre et une espèce, choix irréversible : dragon (feu), griffon (foudre) ou aspic (poison). Le rang 5 mentionne aussi les guivres (glace). Au rang 4, la monture atteint le profil ci-dessous.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| FOR | +7 |
| DEX | +2 |
| CON | +7 |
| INT | −2 |
| SAG | +1 |
| CHA | +0 |
| Init. | 15 |
| DEF | 18 |
| PV | 20 + [5 × niveau] |
| Attaque | +12 |
| DM | 2d6+7 |

## Attaques
| Attaque | Dégâts | Effet spécial |
|---------|--------|---------------|
| Contact | 2d6+7 | Attaque +12 |
| Souffle élémentaire | 4d6, plus 2d6 à moins de 3 m | Portée 40 m ; en cas d'échec du test, 1d6 à toutes les cibles. Action d'attaque de la monture (rang 5 de la voie) |

## Capacités spéciales
- Élément selon l'espèce choisie. Le cavalier obtient une RD de 5 contre cet élément (10 au rang 5 de la voie).
- Vol : la voie le décrit comme une monture ailée, sans donner de vitesse chiffrée en dehors du souffle.

## Tactiques
Monture de combat mature ; le souffle est son action d'attaque au rang 5.

## Loot
Aucun : c'est la monture du PJ.

> *Incertain:* le profil du rang 4 ne détaille pas les différences entre dragon, griffon, aspic et guivre, hors l'élément. Ce n'est pas le profil du [[Dragon-d-Akrahyng]].

<!-- ENTITY: Regles/Mecanique/Voie de la purification -->
---
tags: [#règle, #mécanique, #voie, #prestige]
source: "Livret Joueur, p. 140-144"
---

# Voie de la purification

## Résumé
Voie de prestige de la famille des combattants. Les chasseurs de corruption traquent les forces malfaisantes cachées dans les entrailles des Terres d'Arran. Ce passage s'interrompt au rang 2.

## Rangs
| Rang | Capacité | Effet |
|------|----------|-------|
| 1 | Sentir la corruption (L) | Le PJ se concentre sur une créature à 30 m au plus. Test de SAG difficulté 15 : il détecte si elle possède des pouvoirs paranormaux (voie de mystique ou pouvoirs magiques). Les humanoïdes ont un test opposé d'INT pour résister. Un seul essai par créature. |
| 2 | Combattre la corruption | +1 en attaque et aux DM contre les morts-vivants, les démons et les animaux corrompus (ceux qui possèdent des pouvoirs paranormaux). La phrase suivante est coupée après « Ce bonus pa ». |

## Interactions avec d'autres règles
- Lié à : [[Voies de prestige]]

> *Incertain:* le rang 2 est coupé après « Ce bonus pa ». Les rangs 3 à 5 sont absents de ce passage.
