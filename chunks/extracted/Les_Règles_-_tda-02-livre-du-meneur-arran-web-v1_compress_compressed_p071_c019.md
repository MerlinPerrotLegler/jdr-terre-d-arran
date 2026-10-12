<!-- ENTITY: Bestiaire/Centaure -->
---
tags: [#créature, #bestiaire, #hybride]
type: "Hybride"
nc: "3"
habitat: "Prairies à l'est de l'Ourann, lisière de Birkanie, forêts dépeuplées"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Centaure

## Description
Corps de cheval et buste humain. Très rares : la plupart ont été éradiqués des Terres d'Arran. Quelques peuplades survivent dans les prairies reculées à l'est de l'Ourann, en bordure de la Birkanie, et au cœur des forêts les plus dépeuplées. Ces centaures sont en général primitifs et bestiaux.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 3 |
| Taille | Grande |
| FOR | +6 (+3) |
| DEX | +2 |
| CON | +6* |
| INT | −1 |
| SAG | +1 |
| CHA | +0 |
| DEF | 14 |
| PV | 30 |
| Init. | 15 |

\* CON supérieure : deux d20, garder le meilleur.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Sabots | +8 | 1d6+3 |
| Épée longue | +5 | 1d8+3 |
| Arc long | +4 | 1d8 |

## Capacités spéciales
- **Attaque double (L)** : une attaque de sabot plus une attaque d'épée dans le même tour.
- **Charge (L)** : au plus 30 mètres, puis une attaque. Deux d20, garder le meilleur. Si l'attaque touche, en plus des DM normaux, une victime de taille inférieure ou égale doit réussir un test de FOR opposé ou être renversée. Elle est alors piétinée (ou embrochée) et les DM sont doublés.
- **Hybride** : mélange de deux créatures. La FOR +6 est la puissance globale, mais le buste humain n'octroie que +3 en combat. Il est traité comme un humanoïde pour les attaques mentales, pas pour les attaques physiques. Il en va de même pour la CON s'il progresse dans un profil de personnage.

## Tactiques
Charge ou double attaque (sabot et épée). L'arc est le mode le moins précis. Voir [[Centaure-chasseur]] pour la variante plus dangereuse.

## Régions associées
- Est de l'[[Ourann]]
- Lisière de la Birkanie
- Forêts dépeuplées

<!-- ENTITY: Bestiaire/Centaure-chasseur -->
---
tags: [#créature, #bestiaire, #hybride]
type: "Hybride"
nc: "5"
habitat: "Milieu naturel"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Centaure chasseur

## Description
Centaure plus expérimenté, à l'aise en milieu naturel et capable de soigner avec des plantes.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 5 |
| Taille | Grande |
| FOR | +6 (+3) |
| DEX | +2 |
| CON | +6* |
| INT | +0 |
| SAG | +2 |
| CHA | +0 |
| DEF | 14 |
| PV | 70 |
| Init. | 15 |

\* CON supérieure.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Sabots | +8 | 1d6+5 |
| Épée longue | +9 | 1d8+3 |
| Arc long | +8 | 1d8+2 |

## Capacités spéciales
- **Attaque double (L)** : une attaque de sabots plus une attaque d'épée dans le même tour.
- **Attaque éclair (L)** : une attaque de mêlée avec +4 en attaque et aux DM. À la place, deux attaques à distance dans le même tour.
- **Charge (L)** : au plus 30 mètres, puis une attaque. Deux d20, garder le meilleur. Si l'attaque touche, une victime de taille inférieure ou égale doit réussir un test de FOR opposé ou être renversée ; elle est alors piétinée (ou embrochée) et les DM sont doublés.
- **Forestier** : +5 aux tests de perception, de survie et de discrétion en milieu naturel. Il peut fournir des plantes qui soignent 3d6 PV, une fois par personnage et par jour.

## Tactiques
À distance, deux tirs dans le tour grâce à l'attaque éclair. En mêlée, charge ou double attaque. Le soin végétal est un levier de négociation autant qu'un soutien.

<!-- ENTITY: Bestiaire/Cheval -->
---
tags: [#créature, #bestiaire, #animal, #monture]
type: "Animal"
nc: "1"
habitat: "Domestique"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Cheval

## Description
Cheval de selle, animal domestique peu habitué à se défendre. Il n'est pas apte au stress du combat.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 1 |
| Taille | Grande |
| FOR | +4 |
| DEX | +0 |
| CON | +4* |
| INT | −4 |
| SAG | +2 |
| CHA | +0 |
| DEF | 13 |
| PV | 15 |
| Init. | 10 |

\* CON supérieure.

Le malus de −2 en combat est déjà inclus dans les caractéristiques.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Ruade | +3 | 1d6+4 |

## Capacités spéciales
- **Monture** : double son Mod. de FOR pour porter une charge.
- **Stress du combat** : à chaque tour de combat, le cavalier doit dépenser une action de mouvement et réussir un test de CHA difficulté 10 pour le maîtriser. En cas d'échec, le cheval prend la fuite.

## Tactiques
Fuit si le cavalier rate le test de CHA. Pour une monture de bataille, voir [[Cheval-de-guerre]].

<!-- ENTITY: Bestiaire/Cheval-de-guerre -->
---
tags: [#créature, #bestiaire, #animal, #monture]
type: "Animal"
nc: "1"
habitat: "Domestique"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Cheval de guerre

## Description
Monture entraînée au combat. Ne souffre pas des pénalités du [[Cheval]] de selle : son score d'attaque passe à +5. Peut porter une barde.

## Caractéristiques
Reprendre le profil du [[Cheval]] (NC 1, taille grande, DEF 13, PV 15, Init. 10, FOR +4, DEX +0, CON +4*, INT −4, SAG +2, CHA +0), avec les modifications ci-dessous.

| Élément | Valeur |
|---------|--------|
| Attaque | +5 (au lieu de la ruade à +3) |
| Barde | Voir équipement |

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Attaque de guerre | +5 | Comme la ruade du cheval de selle (1d6+4), le texte ne redonne pas un nouveau dé |

> *Incertain:* les DM de l'attaque ne sont pas réécrits. Seul le score d'attaque est porté à +5.

## Capacités spéciales
- **Caparaçon de mailles** : +3 en DEF, prix 100 pa. La barde inflige au cheval et au cavalier un malus d'Init. égal au bonus de DEF.
- **Barde de plaques de métal** : +5 en DEF, prix 300 pa. Même malus d'Init., égal au bonus de DEF, pour le cheval et le cavalier.
- **Cheval sauvage** non dressé : se défend comme un cheval de guerre léger.
- **Cheval de guerre lourd** : NC +1. +2 en DEF, en attaque et aux DM, et +20 PV. Boss de rang 1.

## Tactiques
Reste au combat sans test de CHA. La barde lourde paie en initiative, pour le cavalier aussi.

<!-- ENTITY: Bestiaire/Crocodile -->
---
tags: [#créature, #bestiaire, #animal]
type: "Animal"
nc: "2"
habitat: "Eaux, berges ; profil aussi valable pour de grands lézards prédateurs"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Crocodile

## Description
Ces caractéristiques valent aussi pour les lézards prédateurs de grande taille (environ 3 mètres) à forte dentition : alligator et autres varans.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 2 |
| Taille | Non précisée |
| FOR | +3* |
| DEX | +0* |
| CON | +3 |
| INT | −4 |
| SAG | +2* |
| CHA | −2 |
| DEF | 15 |
| PV | 15 |
| Init. | 15 |

\* Caractéristiques supérieures.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Morsure | +4 | 1d6+3 |

## Capacités spéciales
- **Embuscade** : au premier tour, si le terrain permet de se dissimuler, la cible doit réussir un test de SAG difficulté 15 ou être surprise. S'il touche une cible surprise : +1d6 DM, et toute créature dont la FOR est inférieure à la sienne est renversée. +5 à tous les tests de discrétion.

## Tactiques
Attendre immobile, surprendre, mordre. Voir [[Grand-crocodile]] et [[Crocodile-geant]].

<!-- ENTITY: Bestiaire/Grand-crocodile -->
---
tags: [#créature, #bestiaire, #animal]
type: "Animal"
nc: "5"
habitat: "Eaux, berges"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Grand crocodile

## Description
Grand crocodile, même logique d'embuscade que le [[Crocodile]], avec une morsure plus lourde et la capacité de saisir sa proie.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 5 |
| Taille | Grande |
| FOR | +8 |
| DEX | +0* |
| CON | +8 |
| INT | −4 |
| SAG | +2* |
| CHA | −2 |
| DEF | 15 |
| PV | 15 |
| Init. | 15 |

\* Caractéristiques supérieures.

> *Incertain:* DEF 15, PV 15 et Init. 15 sont imprimés à l'identique du crocodile NC 2, alors que le NC, la FOR et les dégâts sont plus élevés. Chiffres repris tels quels.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Morsure | +10 | 2d6+8 |

## Capacités spéciales
- **Embuscade** : au premier tour, si le terrain permet de se dissimuler, test de SAG difficulté 15 ou la cible est surprise. Toucher une cible surprise : +1d6 DM, et toute créature de FOR inférieure est renversée. +5 aux tests de discrétion.
- **Dévorer** : sur une attaque réussie avec 15 à 20 au d20, il saisit la proie entre ses crocs ou ses griffes et inflige aussitôt une attaque gratuite supplémentaire. Si la FOR de la cible est inférieure ou égale à la sienne, elle est en plus renversée et immobilisée. Se libérer : test de FOR opposé à son tour, une action de mouvement (et une autre pour se relever).

## Tactiques
Embuscade, puis saisir et ne plus lâcher.

<!-- ENTITY: Bestiaire/Crocodile-geant -->
---
tags: [#créature, #bestiaire, #animal]
type: "Animal"
nc: "8"
habitat: "Eaux ; monstre marin de chasseurs"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Crocodile géant

## Description
Crocodile mythique ou monstre marin, recherché par les chasseurs les plus valeureux — ou les plus inconscients. Environ 12 mètres de long ; la moitié de cette taille est la queue.

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 8 |
| Taille | Énorme |
| FOR | +11 |
| DEX | +0* |
| CON | +11 |
| INT | −4 |
| SAG | +0* |
| CHA | −2 |
| DEF | 20 |
| PV | 110 |
| Init. | 15 |

\* Caractéristiques supérieures.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Morsure | +15 | 3d6+11 |

## Capacités spéciales
- **Embuscade** : au premier tour, si le terrain permet de se dissimuler, test de SAG difficulté 15 ou la cible est surprise. Toucher une cible surprise : +1d6 DM, et toute créature de FOR inférieure est renversée. +5 aux tests de discrétion.
- **Dévorer** : sur 15 à 20 au d20 d'une attaque réussie, saisit la proie et inflige aussitôt une attaque gratuite supplémentaire. Si la FOR de la cible est inférieure ou égale à la sienne, elle est renversée et immobilisée. Libération : test de FOR opposé, action de mouvement, puis une autre pour se relever.
- **Gober** : en utilisant Dévorer, il peut avaler entièrement une cible d'au moins une catégorie de taille inférieure. Test de FOR opposé : en cas d'échec, la victime passe dans l'estomac. Un personnage avalé subit 3d6 DM d'asphyxie et d'acide chaque tour. Il peut attaquer avec une arme pas plus grande qu'une dague en réussissant un test de FOR difficulté 15 à chaque tour. Cette attaque se fait à −5, et les DM sont divisés par deux.

## Tactiques
Surprendre, saisir, avaler. Une fois la proie dans l'estomac, les dégâts d'acide et d'asphyxie s'accumulent sans autre attaque.

<!-- ENTITY: Bestiaire/Demon -->
---
tags: [#créature, #bestiaire, #démon]
type: "Démon"
habitat: "Autre dimension ; incarnation sur les Terres d'Arran"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Démon

## Description
Créatures qui ne sont pas originaires des Terres d'Arran. Maléfiques, elles habitent une autre dimension, l'espace entre les ombres et les cauchemars, perceptible du coin de l'œil ou dans les terreurs. Leurs moyens d'action sur le plan matériel sont limités. Elles cherchent à pervertir les âmes faillibles des mystiques pour s'incarner et prendre leur corps. Ces dépouilles amoindrissent beaucoup leur puissance, mais c'est le seul moyen d'œuvrer ici.

Le royaume des nécromants a été, jusqu'à récemment, leur plus sinistre réussite : trois princes-démons avaient profané les corps de puissants sorciers. Ce qu'il advint d'eux fait partie de la légende de Redwin.

Nature variable. Presque tous portent un pouvoir néfaste immense ; certains préfèrent le contrôle des âmes, d'autres une force inimaginable. Rares sont ceux qui se sont incarnés complètement. Ils restent une menace permanente.

La possession marque l'hôte : yeux sombres sans pupilles, veines noires sous la peau, haleine putride de chairs en décomposition. Parfois le démon se contente de ces stigmates. Très rarement, il s'incarne totalement et révèle sa vraie forme.

Pas de profil unique : voir [[Demon-mineur]], [[Demone-dominatrice]], [[Necromant]] et [[Prince-demon]].

## Capacités spéciales
Tous les démons possèdent les capacités suivantes.

- **Démon** : pas considérés comme des créatures non vivantes, mais ils en partagent de nombreux traits. Ils ne respirent pas, ne dorment jamais, ne connaissent pas la fatigue, sont immunisés au poison et aux maladies non magiques. Ils n'ont pas besoin de nourriture terrestre.
- **Résistance** : par défaut, réduisent les DM de feu et d'acide de 10. D'autres capacités peuvent améliorer cette résistance.
- **Télépathie** : communication avec toute créature jusqu'à 50 mètres, sans langue commune.
- **Immortel** : ne peut être tué sans un rituel spécifique — au minimum un rituel funéraire pour les démons les plus faibles (rang 4 de la voie culturelle de l'ordre du Temple). La mort de l'enveloppe ne fait que le bannir temporairement.
- **Vision dans le noir** : comme en plein jour jusqu'à 30 mètres.

## Rumeurs et légendes
La légende de Redwin raconte le sort des trois princes-démons du royaume des nécromants. Le texte ne donne pas le détail.

<!-- ENTITY: Bestiaire/Demon-mineur -->
---
tags: [#créature, #bestiaire, #démon]
type: "Démon"
nc: "2"
habitat: "Ombres"
source: "Livre du Meneur, p. 71-75"
---

# Créature : Démon mineur

## Description
S'incarne rarement seul : plutôt le suivant d'un prince-démon, sauf si un apprenti mystique a joué avec le feu. Une des rares créatures démoniaques capables de survivre hors d'un hôte. Pas de forme réelle : nuage ténébreux, émanation informe, tapi dans les ombres pour se repaître de la terreur des vivants.

Possède les capacités communes des [[Demon|démons]].

## Caractéristiques
| Caract. | Valeur |
|---------|--------|
| NC | 2 |
| Taille | Non précisée |
| FOR | −2 |
| DEX | +3 |
| CON | −2* |
| INT | +0 |
| SAG | +2 |
| CHA | +0 |
| DEF | 15 |
| PV | 11 |
| Init. | 17 |
| RD | 5/magie |

\* CON supérieure.

## Attaques
| Attaque | Bonus | Dégâts |
|---------|-------|--------|
| Griffes et morsure | +7 | 1d4−1 + venin démoniaque |
| Sous-tension (10 m) | +7 | 1d6 |

## Capacités spéciales
- **Se fondre dans les ombres** : action de mouvement pour disparaître dans les ombres, et une autre pour en ressortir, à 20 m au plus du point de disparition. Tant qu'il y est, insensible à tout type de DM hormis les DM de zone.

> *Incertain:* la capacité « Se fondre dans les ombres » est coupée ici (« Il peut c… »). Venin, vol et voies ne sont pas dans ce passage.
