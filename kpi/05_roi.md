# Dossier de ROI de l'objectif de rang 1 (UE01.B, séance 4)

**L'objectif de rang 1** ([classement](04_classement.md)) : que le SDIS 67 déclenche le dispositif renforcé avec la règle de Q4, c'est-à-dire le FWI seul, un seuil recalé chaque hiver et un plafond de 20 jours par saison.

**La question :** est-ce que ça vaut son coût, par rapport à ne rien changer ?

Calcul : `python -m src.roi` (11 tests), résultats dans [`docs/analyse/roi/`](../docs/analyse/roi/). Choix et hypothèses : [journal des décisions](decisions.md), 08/12. Termes : [glossaire](glossaire.md).

## En bref

- **On compte tout en jours de renfort.** Le prix d'une journée n'est pas public (#41). Pour passer en euros, on multiplie chaque chiffre par ce prix. Le ROI, lui, est un rapport : il ne dépend pas du prix
- **Tout dépend du seuil actuel du SDIS**, qu'on ne connaît pas :
  - **s'il déclenche au niveau « modéré »**, la règle économise des jours. ROI central de **+0,89** sur 5 saisons, retour dès la 2ᵉ saison : pour 1 jour de renfort dépensé, on en récupère 1,89 ;
  - **s'il déclenche au niveau « élevé »**, la règle ajoute environ 14 jours par saison. ROI central de **−0,62**. Il ne devient positif que si un départ couvert vaut plus de 5 jours de renfort.
- **L'hypothèse critique est un bénéfice : les jours économisés.** Une baisse de 48 % fait basculer la décision. La vraie Météo des forêts 2024-2026 donne plus que notre estimation (9,7 jours par saison au lieu de 5,9) : l'estimation est prudente
- **La première chose à faire** : demander au SDIS son seuil actuel (#41). C'est elle qui décide du signe du ROI

## 1. La baseline : ce qui se passe si on ne change rien

- **La pratique actuelle :** le SDIS déclenche chaque jour où la Météo des forêts annonce au moins un niveau donné, sans plafond (supposé). Comme le seuil n'est pas publié, on fait le calcul pour deux niveaux : **« modéré ou plus »** et **« élevé ou plus »**
- **Avant 2024, la Météo des forêts n'existe pas.** On la reconstitue avec le FWI du 67, au seuil qui donne autant de jours que le niveau visé de juin à septembre 2024-2026 :
  - « modéré ou plus » : 60 jours, soit un FWI du 67 d'au moins 18,2 ;
  - « élevé ou plus » : 6 jours, soit un FWI d'au moins 44,4.

  Statut **estimé** : ce proxy garde le nombre de jours, pas forcément les mêmes jours
- **Ce qui n'entre pas dans le ROI :** ce que le SDIS paie déjà, le dispositif lui-même, ses patrouilles, son guet. Seul ce que la règle change compte : quels jours et combien

Saison par saison dans le 67 (`saisons.csv`). Les départs ne comptent que les années où la BDIFF est renseignée dans le 67 (règle P1) :

| Saison | Jours, baseline « modéré » | Jours, baseline « élevé » | Jours, règle de Q4 | Départs du 67 | Couverts « modéré » | Couverts « élevé » | Couverts, règle |
|---|---|---|---|---|---|---|---|
| 2017 | 9 | 0 | 20 | non renseigné | | | |
| 2018 | 39 | 0 | 20 | non renseigné | | | |
| 2019 | 31 | 0 | 20 | non renseigné | | | |
| 2020 | 38 | 0 | 20 | 22 | 5 | 0 | 4 |
| 2021 | 0 | 0 | 0 | non renseigné | | | |
| 2022 | 32 | 2 | 20 | 28 | 15 | 2 | 13 |
| 2023 | 25 | 0 | 20 | 2 | 0 | 0 | 0 |
| 2024 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2025 | 10 | 0 | 11 | 10 | 2 | 0 | 2 |
| 2026 | 50 | 6 | 20 | pas encore publié | | | |

Vérification avec la vraie Météo des forêts, pour « modéré ou plus » dans le 67 :
- 0 jour en 2024, 5 en 2025 et 55 en 2026, soit 60 jours (**sourcé**, archives de la Météo des forêts) ;
- la règle en utilise 31 sur les mêmes saisons.

## 2. Les coûts

Seul ce que la règle ajoute à la baseline. Valeurs du scénario central, en jours de renfort.

| Famille | Poste | Baseline « modéré » | Baseline « élevé » | Statut |
|---|---|---|---|---|
| initial (une fois) | écrire la procédure avec le seuil de l'hiver, former les chefs de salle, installer le calcul | 3 | 3 | hypothèse |
| récurrent (chaque saison) | recaler le seuil chaque hiver, et **mesurer le KPI** quand la BDIFF de l'année sort | 1 | 1 | hypothèse |
| récurrent | jours de renfort en plus de la baseline | 0 | **14,3** par saison (131 jours contre 2 sur 2017-2025) | estimé |
| caché | départs que la baseline couvrait et que la règle ne couvre plus : 0,6 par saison (19 contre 22 sur les 5 saisons renseignées), × la valeur d'un départ couvert | 1,2 par saison | 0 | estimé × hypothèse |
| caché, non chiffré | les jours au-dessus du seuil une fois le plafond atteint : le SDIS doit refuser un renfort un jour dangereux. En 2026, le plafond a coupé 40 jours | - | - | estimé (nombre de jours), non chiffré (en jours de renfort) |

## 3. Les bénéfices

Le SDIS n'encaisse aucune recette : **pas de bénéfice direct**. Ses bénéfices sont des coûts évités ou des effets non monétaires.

| Famille | Bénéfice | Valeur centrale | Statut | Indicateur du jeu qui le mesurera | Plafond, calculé sur la couche nettoyée |
|---|---|---|---|---|---|
| évité | **jours de renfort économisés** : la baseline « modéré » déclenche sans plafond | 5,9 jours par saison (184 contre 131 sur 2017-2025) ; 0 avec la baseline « élevé » | estimé | garde-fou « jours de renfort par saison » | 7,2 jours par saison : les jours de la baseline au-delà du budget de 20 (jusqu'à 19 en 2018 et 30 en 2026) |
| évité | **départs couverts en plus**, × ce que vaut un départ couvert (dégâts évités) | « élevé » : 3,4 départs par saison × 2 jours = 6,8 jours ; « modéré » : aucun (la règle en couvre 0,6 de moins, compté en coût caché) | estimé × **hypothèse** | KPI principal (taux de départs couverts) ; la valeur, par la part des départs de 1 ha ou plus ([plan d'attribution](03_attribution.md), partie B) | 7,2 départs par saison (« modéré ») et 11,2 (« élevé ») : en choisissant après coup les 20 jours qui ont eu le plus de départs |
| non monétaire | **un budget tenu** : jamais plus de 20 jours, alors que la baseline « modéré » en aurait demandé 39 en 2018 et 55 en 2026 | - | estimé (2018), sourcé (2026) | garde-fou « jours au-dessus du seuil recalé, avant le plafond » | - |
| non monétaire | **une règle écrite et refaite chaque hiver** sur des sources publiques : les chefs de centre savent pourquoi un jour est renforcé | - | supposé | critère « Accepted » de RACER | - |

**Ce que vaut un départ couvert** est la vraie inconnue. Aucune source ne chiffre les dégâts qu'un renfort évite sur un départ. On le compte en jours de renfort : 2 dans le scénario central (**hypothèse**). Le [plan d'attribution](03_attribution.md) dit comment le mesurer une fois la règle appliquée.

## 4. Le ROI et l'échéancier

**ROI = (bénéfices − coûts) ÷ coûts, sur 5 saisons (2027 à 2031).** Pourquoi 5 :
- c'est assez pour lire le KPI sur des saisons cumulées : une saison seule est dans le bruit ;
- le seuil est recalé chaque hiver : il n'y a pas d'investissement qui dure au-delà.

Un bénéfice plein dès la première saison ne serait pas crédible : la première saison ne compte que 50 % du bénéfice, le temps de roder la règle (hypothèse).

**Scénario central, baseline « modéré » :**

| Saison | Coûts initiaux | Coûts récurrents | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|
| 2027 | 3,0 | 2,2 | 2,9 | −2,3 | −2,3 |
| 2028 | 0 | 2,2 | 5,9 | +3,7 | **+1,4** |
| 2029 | 0 | 2,2 | 5,9 | +3,7 | +5,1 |
| 2030 | 0 | 2,2 | 5,9 | +3,7 | +8,8 |
| 2031 | 0 | 2,2 | 5,9 | +3,7 | +12,5 |

Coûts : 14,0 jours. Bénéfices : 26,5 jours. **ROI = +0,89.** Délai de retour : la 2ᵉ saison (2028), dans l'horizon.

**Scénario central, baseline « élevé » :**

| Saison | Coûts initiaux | Coûts récurrents | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|
| 2027 | 3,0 | 15,3 | 3,4 | −14,9 | −14,9 |
| 2028 à 2031, chaque saison | 0 | 15,3 | 6,8 | −8,5 | jusqu'à −49,1 |

Coûts : 79,7 jours. Bénéfices : 30,6 jours. **ROI = −0,62.** Le cumul ne repasse jamais au-dessus de zéro dans l'horizon.

## 5. Trois scénarios

Seules les hypothèses changent. Les deux écarts estimés restent ceux des données : ils sont testés à la partie 6. La valeur d'un départ couvert va toujours dans le sens défavorable au ROI pour le scénario prudent.

| Baseline | Scénario | Valeur d'un départ couvert | Mise en place | Suivi par saison | Bénéfice la 1ʳᵉ saison | Coûts | Bénéfices | ROI | Délai de retour |
|---|---|---|---|---|---|---|---|---|---|
| « modéré » | prudent | 5 | 5 | 2 | 25 % | 30,0 | 25,0 | **−0,17** | pas dans l'horizon |
| « modéré » | central | 2 | 3 | 1 | 50 % | 14,0 | 26,5 | **+0,89** | 2ᵉ saison |
| « modéré » | optimiste | 0,5 | 1 | 0,5 | 100 % | 5,0 | 29,4 | **+4,89** | 1ʳᵉ saison |
| « élevé » | prudent | 0,5 | 5 | 2 | 25 % | 86,7 | 7,2 | **−0,92** | pas dans l'horizon |
| « élevé » | central | 2 | 3 | 1 | 50 % | 79,7 | 30,6 | **−0,62** | pas dans l'horizon |
| « élevé » | optimiste | 5 | 1 | 0,5 | 100 % | 75,2 | 85,0 | **+0,13** | 1ʳᵉ saison |

## 6. Sensibilité et hypothèse critique

Un paramètre à la fois, à partir du scénario central (`sensibilite.csv`). La dernière colonne donne la plus petite variation qui change le signe du ROI. Le calcul cherche par pas de 1 %, dans les deux sens.

**Baseline « modéré »** (ROI central +0,89) :

| Paramètre | Statut | −50 % | −20 % | +20 % | +50 % | Bascule à |
|---|---|---|---|---|---|---|
| **jours économisés (5,9)** | estimé | −0,05 | +0,51 | +1,27 | +1,84 | **−48 %** |
| départs couverts gagnés (−0,6) | estimé | +1,41 | +1,07 | +0,74 | +0,56 | +209 % |
| valeur d'un départ couvert (2) | hypothèse | +1,41 | +1,07 | +0,74 | +0,56 | +209 % (au-delà de 6,2 jours) |
| suivi par saison (1) | hypothèse | +1,30 | +1,04 | +0,77 | +0,61 | +251 % |
| mise en place (3) | hypothèse | +1,12 | +0,98 | +0,82 | +0,71 | +417 % |
| bénéfice la 1ʳᵉ saison (50 %) | hypothèse | +0,79 | +0,85 | +0,93 | +1,00 | jamais |

**Baseline « élevé »** (ROI central −0,62) :

| Paramètre | Statut | −50 % | −20 % | +20 % | +50 % | Bascule à |
|---|---|---|---|---|---|---|
| **jours ajoutés (14,3)** | estimé | −0,30 | −0,53 | −0,67 | −0,74 | **−69 %** (4,4 jours ajoutés par saison) |
| départs couverts gagnés (3,4) | estimé | −0,81 | −0,69 | −0,54 | −0,42 | +161 % (8,9 par saison) |
| valeur d'un départ couvert (2) | hypothèse | −0,81 | −0,69 | −0,54 | −0,42 | +161 % (au-delà de 5,2 jours) |
| suivi, mise en place, 1ʳᵉ saison | hypothèse | autour de −0,6 | | | | jamais, ou au-delà de ±900 % |

**L'hypothèse critique, dans les deux cas, ce sont les jours de renfort : économisés ou ajoutés.** C'est un bénéfice avec la baseline « modéré », comme le prévoit le cours. On le vérifie par le calcul : avec la vraie Météo des forêts de 2024-2026, la pratique « modéré » a utilisé 60 jours dans le 67, la règle 31. Ça fait 9,7 jours économisés par saison, 64 % de plus que notre estimation. La conclusion de la baseline « modéré » tient donc. Ces 3 saisons sont courtes, et 2026 en fait la moitié.

**Le paramètre qui ne joue pas :** le prix d'une journée de renfort. Il multiplie les coûts et les bénéfices par le même nombre.

## 7. Le lien avec l'attribution

Le [plan d'attribution](03_attribution.md) dit quel écart, sur quel indicateur, confirmerait ce ROI après 2027 :

- **avec la baseline « modéré »** :
  - la règle doit économiser **au moins 3,1 jours de renfort par saison** par rapport aux jours où la Météo des forêts annonce « modéré » (point de bascule, −48 %). Se lit sur le garde-fou des jours de renfort, saisons 2027 à 2029 cumulées ;
  - le taux de départs couverts ne doit pas baisser de plus que le bruit (24,7 points d'une saison à l'autre) : partie A du plan.
- **avec la baseline « élevé »** : la règle doit couvrir au moins 8,9 départs de plus par saison dans le 67 (avec la valeur centrale d'un départ). C'est sous le plafond (11,2 en choisissant les jours après coup), mais près de lui, et dans le 67 la BDIFF ne compte que quelques départs par saison. Seules les interventions du SDIS 67 permettraient de le vérifier (partie B du plan, #41)
- **la valeur d'un départ couvert** se mesure par la partie B : moins de départs de 1 ha ou plus les jours de renfort que les jours de même danger sans renfort. Sans cette baisse, la valeur d'un départ couvert tend vers 0. Le ROI de la baseline « modéré » reste alors positif, puisqu'il repose sur les jours économisés (ROI de +2,31 avec une valeur nulle). Celui de la baseline « élevé » tombe à −1

## 8. Les limites

- **Le seuil actuel du SDIS n'est pas connu (#41)**, et c'est lui qui décide du signe du ROI
- **La baseline avant 2024 est reconstituée** avec le FWI : bon nombre de jours, pas forcément les mêmes jours que la Météo des forêts. Sur 2025, la seule saison où l'on peut comparer directement dans le Grand Est :
  - le niveau « modéré » couvre 9 départs en 69 journées-départements ;
  - la règle en couvre 11 en 110.

  Par jour, la règle ne fait pas mieux cette année-là, mais 58 départs, c'est une seule saison dans le bruit
- **Le budget de 20 jours est supposé.** Avec un autre budget, les jours économisés changent ; les résultats pour 10 et 30 jours sont dans la [fiche du KPI principal](02_fiches_indicateurs.md)
- **Si les jours de renfort sont payés d'avance** (un budget fixe consommé ou pas), les jours ajoutés de la baseline « élevé » ne coûtent rien de plus. Son ROI devient positif dès qu'un départ couvert vaut plus d'environ un demi-jour de renfort (coûts de 8 jours sur 5 saisons, contre 15,3 départs couverts en plus). On ne sait pas comment le SDIS paie ses renforts (#41)
- **Les départs du 67 sont peu nombreux** dans la BDIFF : 63 sur 2020-2025, dont 22 couverts au mieux. Les écarts de départs couverts (−0,6 ou +3,4 par saison) ont une grosse marge
- **Un feu évité ne se voit pas** : le bénéfice d'un départ qui n'a jamais eu lieu n'est pas compté
