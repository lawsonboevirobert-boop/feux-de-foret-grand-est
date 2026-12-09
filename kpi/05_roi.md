# Dossier de ROI de l'objectif de rang 1 (UE01.B, séance 4)

**L'objectif de rang 1** ([classement](04_classement.md)) : que le SDIS 67 déclenche le dispositif renforcé avec la règle de Q4, c'est-à-dire le FWI seul, un seuil recalé chaque hiver et un plafond de 20 jours par saison.

**La question :** est-ce que ça vaut son coût, par rapport à ne rien changer ?

Calcul : `python -m src.roi` (16 tests), résultats dans [`docs/analyse/roi/`](../docs/analyse/roi/). Choix et hypothèses : [journal des décisions](decisions.md), 08/12. Termes : [glossaire](glossaire.md).

## En bref

- **On compte tout en jours de renfort.** Le prix d'une journée n'est pas public (#41). Pour passer en euros, on multiplie chaque chiffre par ce prix. Le ROI, lui, est un rapport : il ne dépend pas du prix
- **Sur les étés de 2017 à 2025, le ROI central est négatif**, quel que soit le seuil actuel du SDIS :
  - **s'il déclenche au niveau « modéré »**, la règle n'économise que 1,1 jour de renfort par saison. C'est moins que ce que coûtent sa mise en place et son suivi : ROI central de **−0,38** ;
  - **s'il déclenche au niveau « élevé »**, la règle ajoute 14 jours par saison : ROI central de **−0,62**. Il ne devient positif que si un départ couvert vaut plus de 5,2 jours de renfort.
- **Ce que la règle apporte à coup sûr ne se compte pas en jours :** un budget tenu (jamais plus de 20 jours, quand la pratique « modéré » en a demandé 55 en 2026) et des jours mieux choisis (97 départs couverts sur 614, contre environ 36 avec autant de jours tirés au hasard)
- **Elle n'économise vraiment des jours que pendant les étés comme 2026** : 35 jours cette saison-là. L'hypothèse critique est donc **la fréquence de ces étés**. Avec la baseline « modéré », le ROI central devient positif dès qu'un été sur 50 ressemble à 2026. Mais 2026 est le seul été de ce genre en 21 saisons : c'est une hypothèse, pas une mesure
- **La première chose à faire** : demander au SDIS son seuil actuel (#41). Avec « élevé », aucun été chaud ne rend la règle rentable en jours

## 1. La baseline : ce qui se passe si on ne change rien

- **La pratique actuelle :** le SDIS déclenche chaque jour où la Météo des forêts annonce au moins un niveau donné, sans plafond (supposé). Comme le seuil n'est pas publié, on fait le calcul pour deux niveaux : **« modéré ou plus »** et **« élevé ou plus »**
- **Lequel est le plus vraisemblable :** en 2024 et 2025, le niveau « élevé » n'a été atteint aucun jour dans le 67. Avec ce seuil, il n'y aurait eu aucune fausse alerte, alors que les chefs de centre se plaignent de jours de renfort sans feu (commande, [diagnostic](01_diagnostic_objectifs.md), partie 1). La baseline « modéré » est donc la plus vraisemblable. C'est un argument, pas une preuve (supposé) : la plainte peut porter sur 2026, qui a eu 6 jours « élevé »
- **Avant 2024, la Météo des forêts n'existe pas.** On la reconstitue avec le FWI du 67. Le seuil de FWI est celui qui donne autant de jours que le niveau visé, sur les jours de juin à septembre 2024-2026 où l'on a **à la fois** le niveau et le FWI :
  - « modéré ou plus » : 49 jours, soit un FWI du 67 d'au moins 20,6 ;
  - « élevé ou plus » : 6 jours, soit un FWI d'au moins 44,4.

  Statut **estimé** : ce proxy garde le nombre de jours, pas forcément les mêmes jours. Le FWI 2026 s'arrête fin août : les jours de septembre 2026 n'entrent pas dans le calage
- **Ce qui n'entre pas dans le ROI :** ce que le SDIS paie déjà, le dispositif lui-même, ses patrouilles, son guet. Seul ce que la règle change compte : quels jours et combien

Saison par saison dans le 67 (`saisons.csv`). Les jours portent sur les 9 saisons 2017-2025. Les départs ne comptent que les 5 saisons où la BDIFF est renseignée dans le 67 (règle P1) :

| Saison | Jours, baseline « modéré » | Jours, baseline « élevé » | Jours, règle de Q4 | Départs du 67 | Couverts « modéré » | Couverts « élevé » | Couverts, règle |
|---|---|---|---|---|---|---|---|
| 2017 | 7 | 0 | 20 | non renseigné | | | |
| 2018 | 32 | 0 | 20 | non renseigné | | | |
| 2019 | 23 | 0 | 20 | non renseigné | | | |
| 2020 | 24 | 0 | 20 | 22 | 4 | 0 | 4 |
| 2021 | 0 | 0 | 0 | non renseigné | | | |
| 2022 | 29 | 2 | 20 | 28 | 13 | 2 | 13 |
| 2023 | 20 | 0 | 20 | 2 | 0 | 0 | 0 |
| 2024 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2025 | 6 | 0 | 11 | 10 | 2 | 0 | 2 |
| 2017-2025 | **141** | **2** | **131** | 63 | **19** | **2** | **19** |
| 2026 | 43 (juin à août) | 6 | 20 | pas encore publié | | | |

Vérification avec la vraie Météo des forêts, pour « modéré ou plus » dans le 67 (**sourcé**, archives de la Météo des forêts) :
- 0 jour en 2024, 5 en 2025 et 55 en 2026, soit 60 jours (en 2026, toute la période de publication : 54 jours de juin à septembre, plus le 31 mai). La règle en utilise 31 sur les mêmes saisons ;
- **mais tout l'écart vient de 2026.** Sur 2024 et 2025, la vraie Météo des forêts donne 5 jours, et la règle en utilise 11, soit 3 de plus par saison. En 2026 : 55 contre 20 ;
- 2026 pèse aussi sur le calage de la baseline reconstituée : 43 des 49 jours « modéré » appariés sont de 2026.

## 2. Les coûts

Seul ce que la règle ajoute à la baseline. Valeurs du scénario central, en jours de renfort.

| Famille | Poste | Baseline « modéré » | Baseline « élevé » | Statut |
|---|---|---|---|---|
| initial (une fois) | écrire la procédure avec le seuil de l'hiver, former ceux qui déclenchent, installer le calcul | 3 | 3 | hypothèse |
| récurrent (chaque saison) | recaler le seuil chaque hiver, et **mesurer le KPI** quand la BDIFF de l'année sort | 1 | 1 | hypothèse |
| récurrent | jours de renfort en plus de la baseline | 0 | **14,3** par saison (131 jours contre 2 sur 2017-2025) | estimé |
| caché | départs que la baseline couvrait et que la règle ne couvre plus | 0 (19 contre 19 sur les 5 saisons renseignées) | 0 | estimé |
| caché, non chiffré | les jours au-dessus du seuil une fois le plafond atteint : le SDIS doit refuser un renfort un jour dangereux. En 2026, le plafond a coupé 40 jours. Les départs de ces jours-là ne sont pas encore connus (BDIFF 2026 publiée en 2027) | - | - | estimé (nombre de jours), non chiffré (en départs) |

## 3. Les bénéfices

Le SDIS n'encaisse aucune recette : **pas de bénéfice direct**. Ses bénéfices sont des coûts évités ou des effets non monétaires.

| Famille | Bénéfice | Valeur centrale | Statut | Indicateur du jeu qui le mesurera | Plafond, calculé sur la couche nettoyée |
|---|---|---|---|---|---|
| évité | **jours de renfort économisés** : la baseline « modéré » déclenche sans plafond | 1,1 jour par saison (141 contre 131 sur les 9 saisons 2017-2025) ; 0 avec la baseline « élevé » | estimé | garde-fou « jours de renfort par saison » | 3,1 jours par saison : les jours de la baseline au-delà du budget de 20 (jusqu'à 12 en 2018). En 2026, 35 jours avec la vraie Météo des forêts |
| évité | **départs couverts en plus**, × ce que vaut un départ couvert (dégâts évités) | « élevé » : 3,4 départs par saison × 2 jours = 6,8 jours ; « modéré » : aucun (19 départs couverts de part et d'autre) | estimé × **hypothèse** | KPI principal (taux de départs couverts) ; la valeur, par la part des départs de 1 ha ou plus ([plan d'attribution](03_attribution.md), partie B) | 7,8 départs par saison (« modéré ») et 11,2 (« élevé ») : en choisissant après coup les 20 jours qui ont eu le plus de départs |
| non monétaire | **un budget tenu** : jamais plus de 20 jours, alors que la baseline « modéré » en aurait demandé 32 en 2018 et 55 en 2026 | - | estimé (2018), sourcé (2026) | garde-fou « jours au-dessus du seuil recalé, avant le plafond » | - |
| non monétaire | **des jours mieux choisis** : sur 9 saisons, 97 départs couverts sur 614, contre environ 36 avec le même nombre de jours tirés au hasard ([classement](04_classement.md), partie 3) | - | estimé | KPI principal et gain sur le hasard | - |
| non monétaire | **une règle écrite et refaite chaque hiver** sur des sources publiques : les chefs de centre savent pourquoi un jour est renforcé | - | supposé | critère « Accepted » de RACER | - |

**Ce que vaut un départ couvert** est la vraie inconnue. Aucune source ne chiffre les dégâts qu'un renfort évite sur un départ. On le compte en jours de renfort : 2 dans le scénario central (**hypothèse**). Pourquoi 2 :
- un ordre de grandeur tiré de nos données : de 2020 à 2025, dans le 67, la règle couvre 19 départs avec 71 jours de renfort, soit un départ couvert pour 3,7 jours. Si le renfort ne servait qu'à couvrir des départs, payer ces jours voudrait dire qu'un départ couvert vaut au moins 3,7 jours pour le SDIS. Le renfort sert aussi à dissuader et à surveiller : on prend une valeur plus basse, 2, pour ne pas gonfler le bénéfice ;
- les scénarios l'encadrent de 0,5 à 5 ;
- avec la baseline « modéré », cette valeur ne change rien : la règle couvre autant de départs que la baseline.

Le [plan d'attribution](03_attribution.md) dit comment la mesurer une fois la règle appliquée.

## 4. Le ROI et l'échéancier

**ROI = (bénéfices − coûts) ÷ coûts, sur 5 saisons (2027 à 2031).** Pourquoi 5 :
- c'est assez pour lire le KPI sur des saisons cumulées : une saison seule est dans le bruit ;
- le seuil est recalé chaque hiver : il n'y a pas d'investissement qui dure au-delà.

Un bénéfice plein dès la première saison ne serait pas crédible : la première saison ne compte que 50 % du bénéfice, le temps de roder la règle (hypothèse).

**Scénario central, baseline « modéré », étés comme 2017-2025 :**

| Saison | Coûts initiaux | Coûts récurrents | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|
| 2027 | 3,0 | 1,0 | 0,6 | −3,4 | −3,4 |
| 2028 à 2031, chaque saison | 0 | 1,0 | 1,1 | +0,1 | jusqu'à −3,0 |

Coûts : 8,0 jours. Bénéfices : 5,0 jours. **ROI = −0,38.** Le cumul ne repasse pas au-dessus de zéro dans l'horizon : il faudrait 27 saisons de plus.

**Scénario central, baseline « élevé » :**

| Saison | Coûts initiaux | Coûts récurrents | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|
| 2027 | 3,0 | 15,3 | 3,4 | −14,9 | −14,9 |
| 2028 à 2031, chaque saison | 0 | 15,3 | 6,8 | −8,5 | jusqu'à −49,1 |

Coûts : 79,7 jours. Bénéfices : 30,6 jours. **ROI = −0,62.** Le cumul ne repasse jamais au-dessus de zéro dans l'horizon.

## 5. Trois scénarios

Seules les hypothèses changent. Les deux écarts estimés restent ceux des données : ils sont testés à la partie 6. Pour le scénario prudent, la valeur d'un départ couvert va toujours dans le sens défavorable au ROI.

| Baseline | Scénario | Valeur d'un départ couvert | Mise en place | Suivi par saison | Bénéfice la 1ʳᵉ saison | Coûts | Bénéfices | ROI | Délai de retour |
|---|---|---|---|---|---|---|---|---|---|
| « modéré » | prudent | 0,5 | 5 | 2 | 25 % | 15,0 | 4,7 | **−0,69** | pas dans l'horizon |
| « modéré » | central | 2 | 3 | 1 | 50 % | 8,0 | 5,0 | **−0,38** | pas dans l'horizon |
| « modéré » | optimiste | 5 | 1 | 0,5 | 100 % | 3,5 | 5,6 | **+0,59** | 2ᵉ saison |
| « élevé » | prudent | 0,5 | 5 | 2 | 25 % | 86,7 | 7,2 | **−0,92** | pas dans l'horizon |
| « élevé » | central | 2 | 3 | 1 | 50 % | 79,7 | 30,6 | **−0,62** | pas dans l'horizon |
| « élevé » | optimiste | 5 | 1 | 0,5 | 100 % | 75,2 | 85,0 | **+0,13** | 1ʳᵉ saison |

Avec la baseline « modéré », seul le scénario optimiste passe positif, et uniquement parce que la mise en place et le suivi y coûtent presque rien.

## 6. Sensibilité et hypothèse critique

Un paramètre à la fois, à partir du scénario central (`sensibilite.csv`). La dernière colonne donne la plus petite variation qui change le signe du ROI. Le calcul cherche par pas de 1 %, dans les deux sens.

**Baseline « modéré »** (ROI central −0,38) :

| Paramètre | Statut | −50 % | −20 % | +20 % | +50 % | Bascule à |
|---|---|---|---|---|---|---|
| **jours économisés (1,1)** | estimé | −0,69 | −0,50 | −0,25 | −0,06 | **+61 %** (1,8 jour par saison) |
| suivi par saison (1) | hypothèse | −0,09 | −0,29 | −0,44 | −0,52 | −61 % (0,4 jour par saison) |
| mise en place (3) | hypothèse | −0,23 | −0,32 | −0,42 | −0,47 | jamais (même gratuite, le ROI reste nul) |
| bénéfice la 1ʳᵉ saison (50 %) | hypothèse | −0,41 | −0,39 | −0,36 | −0,34 | jamais |
| départs couverts gagnés (0) et valeur d'un départ (2) | estimé, hypothèse | sans effet | | | | jamais : la règle couvre autant de départs que la baseline |

**Baseline « élevé »** (ROI central −0,62) :

| Paramètre | Statut | −50 % | −20 % | +20 % | +50 % | Bascule à |
|---|---|---|---|---|---|---|
| **jours ajoutés (14,3)** | estimé | −0,30 | −0,53 | −0,67 | −0,74 | **−69 %** (4,4 jours ajoutés par saison) |
| départs couverts gagnés (3,4) | estimé | −0,81 | −0,69 | −0,54 | −0,42 | +161 % (8,9 par saison) |
| valeur d'un départ couvert (2) | hypothèse | −0,81 | −0,69 | −0,54 | −0,42 | +161 % (au-delà de 5,2 jours) |
| suivi, mise en place, 1ʳᵉ saison | hypothèse | autour de −0,6 | | | | jamais, ou au-delà de ±900 % |

**Avec la baseline « modéré », deux paramètres basculent à 61 % :** les jours économisés et le coût du suivi. Celui qui compte, ce sont les jours économisés. Le coût du suivi est un choix du SDIS, qu'il connaît. Les jours économisés, eux, dépendent de l'été : 1,1 en moyenne sur 2017-2025, mais 35 en 2026 à lui seul. C'est un bénéfice, comme le prévoit le cours.

**L'hypothèse critique est donc la fréquence des étés comme 2026.** On la vérifie par le calcul (`etes.csv`), avec la baseline « modéré » et le scénario central. Une saison ordinaire économise 1,1 jour, un été comme 2026 en économise 35 (55 jours « modéré » de la vraie Météo des forêts, contre 20 pour la règle) :

| Part des saisons comme 2026 | 0 | 2 % | 5 % | 10 % | 20 % |
|---|---|---|---|---|---|
| Jours économisés par saison | 1,1 | 1,8 | 2,8 | 4,5 | 7,9 |
| ROI central | −0,38 | +0,01 | +0,58 | +1,53 | +3,44 |

- **Le ROI bascule dès qu'un été sur 50 ressemble à 2026.** C'est un seuil bas, mais on ne sait pas estimer cette fréquence : 2026 est le seul été de ce genre en 21 saisons (2006-2026). Ses 50 jours au-dessus du seuil de la fiche (de mars à août seulement) dépassent tout l'historique, dont 2020, la plus proche, avec 40 ([tableau du jeu](02_fiches_indicateurs.md#référence-bruit-et-seuil-dalerte-de-chaque-indicateur-séance-3)). Une seule observation ne fait pas une fréquence (**hypothèse**)
- **Ce que ce calcul ne compte pas :** dans un été comme 2026, le plafond refuse le renfort 35 jours où la baseline l'aurait lancé. Les départs de ces jours-là sont un coût caché. Il suffirait de 18 départs couverts perdus (à 2 jours chacun) pour annuler les 35 jours économisés, et le 67 compte entre 1 et 28 départs par saison dans la BDIFF de 2020-2025. On le saura en 2027, avec la BDIFF 2026
- **Avec la baseline « élevé »,** les étés chauds ne changent rien : en 2026, la règle a aussi ajouté 14 jours (20 contre 6)

**Le paramètre qui ne joue pas :** le prix d'une journée de renfort. Il multiplie les coûts et les bénéfices par le même nombre.

## 7. Le lien avec l'attribution

Le [plan d'attribution](03_attribution.md) dit quel écart, sur quel indicateur, confirmerait ce ROI après 2027 :

- **avec la baseline « modéré »** :
  - la règle doit économiser **au moins 1,8 jour de renfort par saison** par rapport aux jours où la Météo des forêts annonce « modéré » (point de bascule, +61 %), soit 5,4 jours sur les saisons 2027 à 2029 cumulées. Se lit sur le garde-fou des jours de renfort ;
  - les départs des jours refusés par le plafond doivent être comptés : c'est le coût caché d'un été chaud. Ils se lisent dans la partie A du plan, qui compare la règle et la pratique actuelle sur les mêmes départs ;
  - le taux de départs couverts ne doit pas baisser au-delà de son seuil d'alerte (partie A du plan).
- **avec la baseline « élevé »** : la règle doit couvrir au moins 8,9 départs de plus par saison dans le 67 (avec la valeur centrale d'un départ). C'est sous le plafond (11,2 en choisissant les jours après coup), mais près de lui, et dans le 67 la BDIFF ne compte que quelques départs par saison. Seules les interventions du SDIS 67 permettraient de le vérifier (partie B du plan, #41)
- **la valeur d'un départ couvert** se mesure par la partie B : moins de départs de 1 ha ou plus les jours de renfort que les jours de même danger sans renfort. Sans cette baisse, la valeur d'un départ couvert tend vers 0. Le ROI de la baseline « modéré » ne bouge pas (−0,38), puisqu'il ne repose que sur les jours économisés. Celui de la baseline « élevé » tombe à −1

## 8. Les limites

- **Le seuil actuel du SDIS n'est pas connu (#41).** Les deux baselines donnent un ROI central négatif, mais pas pour la même raison, et pas avec le même remède : avec « modéré », il faut des étés chauds ; avec « élevé », il faut qu'un départ couvert vaille cher
- **La baseline avant 2024 est reconstituée** avec le FWI : bon nombre de jours, pas forcément les mêmes jours que la Météo des forêts. Son calage repose surtout sur 2026 (43 des 49 jours « modéré »), et le FWI de septembre 2026 manque. Sur 2025, la seule saison où l'on peut comparer directement dans le Grand Est :
  - le niveau « modéré » couvre 9 départs en 69 journées-départements ;
  - la règle en couvre 11 en 110.

  Par jour, la règle ne fait pas mieux cette année-là, mais 58 départs, c'est une seule saison dans le bruit
- **La fréquence des étés comme 2026 ne s'estime pas** sur 21 saisons qui n'en comptent qu'un. Le ROI « modéré » dépend de cette fréquence plus que de tout le reste
- **Le budget de 20 jours est supposé.** Avec un autre budget, les jours économisés changent ; les résultats pour 10 et 30 jours sont dans la [fiche du KPI principal](02_fiches_indicateurs.md)
- **Si les jours de renfort sont payés d'avance** (un budget fixe consommé ou pas), les jours ajoutés de la baseline « élevé » ne coûtent rien de plus. Son ROI devient positif dès qu'un départ couvert vaut plus d'environ un demi-jour de renfort (coûts de 8 jours sur 5 saisons, contre 15,3 départs couverts en plus). On ne sait pas comment le SDIS paie ses renforts (#41)
- **Les départs du 67 sont peu nombreux** dans la BDIFF : 63 sur les 5 saisons renseignées de 2020-2025, dont 19 couverts par la règle comme par la baseline « modéré ». Les écarts de départs couverts (0 ou +3,4 par saison) ont une grosse marge
- **Un feu évité ne se voit pas** : le bénéfice d'un départ qui n'a jamais eu lieu n'est pas compté
