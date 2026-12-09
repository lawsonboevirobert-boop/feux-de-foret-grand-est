# Comparer les années de 2006 à 2026

Pour l'équipe et pour la réponse au SDIS, état au 07/12/2026. Calculs refaits par `python -m src.annees`, détail dans [`annees/comparaison.csv`](annees/comparaison.csv) et les tables `annees/meteo_*.csv`.

## 1. En bref

- Les feux de la BDIFF ne se comparent pas d'une année à l'autre : le nombre de départements qui saisissent va de 0 à 10.
- Les feux de végétation des statistiques des SIS se comparent : tous les départements, chaque année (sauf 2010-2013, sans détail).
- Le FWI de Copernicus suit les feux réels. Sur les 13 années où on a les deux, le FWI moyen de la saison et les feux de végétation des SIS du Grand Est montent et descendent ensemble : corrélation de rang de **0,87**, et **0,90** avec les jours au-dessus du seuil de 23,0.
- 2026 est la saison la plus dangereuse jamais enregistrée dans nos données (2006-2026) d'après le FWI : de mars à août, un FWI moyen de 14,5 (record précédent : 11,7 en 2020) et 50 jours au-dessus du seuil (32 en 2020). Ses feux ne seront publiés qu'en 2027.
- La Météo des forêts, seule source de 2026 complète, le confirme : 683 jours × département au niveau « modéré » ou plus dans le Grand Est, contre 69 en 2025. Cette année-là, le FWI et le niveau officiel disent la même chose, et le niveau annoncé deux jours avant était déjà le bon pour 86 % des jours à risque.

## 2. Ce que chaque source permet de comparer

| Source | Années | Se compare d'une année à l'autre ? |
|---|---|---|
| BDIFF (feux de forêt saisis) | 2006-2025 | **non** : de 0 à 10 départements qui saisissent selon l'année (2 en 2018, 10 en 2025). Une hausse peut venir de la saisie (règle P1) |
| statistiques des SIS (feux de végétation) | 2008-2009 et 2014-2024 | **oui** : tous les départements chaque année. Pas de détail des feux de végétation de 2010 à 2013 (règle S2), et 2025 pas encore publié. Les feux de végétation comptent aussi les champs, talus et broussailles |
| FWI de Copernicus | 2006 à août 2026 | **oui** : le même calcul chaque jour, sur toute la région. Mais c'est un danger météo, pas un nombre de feux |
| Météo des forêts | juin à septembre, 2024-2026 | sur 3 saisons seulement |

## 3. Année par année, Grand Est

| Année | Feux BDIFF | Départements qui saisissent | Feux de végétation SIS | FWI moyen (mars-octobre) | Jours FWI > 23,0 |
|---|---|---|---|---|---|
| 2006 | 5 | 1 | | 4,3 | 8 |
| 2007 | 11 | 3 | | 3,9 | 0 |
| 2008 | 9 | 2 | 2 972 | 3,3 | 0 |
| 2009 | non renseigné | 0 | 3 760 | 5,3 | 1 |
| 2010 | 26 | 4 | sans détail | 4,2 | 1 |
| 2011 | 11 | 2 | sans détail | 6,3 | 6 |
| 2012 | 12 | 5 | sans détail | 4,2 | 0 |
| 2013 | 3 | 3 | sans détail | 4,1 | 3 |
| 2014 | 17 | 3 | 4 017 | 5,0 | 7 |
| 2015 | 22 | 5 | 6 512 | 7,7 | 16 |
| 2016 | 5 | 2 | 2 709 | 4,7 | 2 |
| 2017 | 16 | 2 | 3 448 | 5,8 | 4 |
| 2018 | 8 | 2 | 5 041 | 10,0 | 24 |
| 2019 | 48 | 4 | 5 869 | 8,7 | 26 |
| 2020 | 175 | 9 | 5 548 | 10,9 | 40 |
| 2021 | 70 | 7 | 2 489 | 3,4 | 0 |
| 2022 | 174 | 9 | 5 442 | 8,8 | 25 |
| 2023 | 55 | 8 | 4 040 | 7,6 | 14 |
| 2024 | 10 | 5 | 1 824 | 2,7 | 0 |
| 2025 | 58 | 10 | pas encore publié | 6,2 | 5 |
| 2026 | publié en 2027 | – | pas encore publié | 14,5 (mars-août) | 50 (jusqu'en août) |

- **2008 et 2018** ont presque autant de feux saisis dans la BDIFF (9 et 8), mais les SIS comptent 2 972 feux de végétation en 2008 et 5 041 en 2018. La BDIFF ne voit pas la différence parce que 2 départements seulement saisissaient ces deux années-là.
- **Les années chaudes** (2015, 2018 à 2020, 2022) dépassent 5 000 feux de végétation ; **les années humides** (2021, 2024) restent sous 2 500. Le FWI suit le même ordre.

## 4. Le FWI suit les feux réels

Corrélation de rang (Spearman) sur les 13 années où les SIS ont le détail des feux de végétation (2008, 2009, 2014 à 2024) :

| Comparaison | Corrélation | Valeur p |
|---|---|---|
| FWI moyen de mars à octobre, et feux de végétation du Grand Est | **0,87** | 0,0001 |
| jours au-dessus du seuil de 23,0, et feux de végétation du Grand Est | **0,90** | 0,00003 |
| FWI moyen du Grand Est, et feux de végétation du Bas-Rhin seul | 0,58 | 0,04 |

La valeur p est la chance d'observer un lien aussi fort si le FWI n'avait rien à voir avec le nombre de feux : même sur 13 années, elle est très faible pour le Grand Est (calcul proposé par Denis sur #112).

- C'est un argument de plus pour déclencher le renfort sur le FWI (réponse au SDIS, partie 3) : d'une année à l'autre, il dit quelles saisons auront beaucoup de feux.
- Le lien est plus faible pour le Bas-Rhin seul. Un seul département a moins de feux, et certaines années s'écartent : 2017 est l'année la plus basse (164 feux de végétation) alors que son FWI est dans la moyenne (5,8).
- C'est une corrélation entre années, sur 13 valeurs : elle ne dit pas quel jour un feu part. Le choix des jours est testé à part (`test-h3.md`, `budget-jours-q4.md`).

## 5. 2026 : la saison la plus dangereuse de la série

Le FWI de 2026 s'arrête au 31 août : Copernicus a cessé de mettre ce jeu à jour le 16/11/2026. Pour comparer, toutes les années sont prises de mars à août :

| | 2026 | Record précédent |
|---|---|---|
| FWI moyen du Grand Est, mars-août | **14,5** | 11,7 (2020) |
| jours au-dessus du seuil de 23,0, mars-août | **50** | 32 (2020) |

La Météo des forêts dit la même chose : dans le Bas-Rhin, 54 jours « modéré » ou plus de juin à septembre 2026, contre 5 en 2025 et aucun en 2024. Avec le seuil de 23,0 et un budget de 20 jours, le 20e jour de renfort de 2026 tombe le 13 juillet (le 28 juillet en 2020) : c'est exactement le cas où un plafond de jours laisse la fin de l'été sans renfort (`budget-jours-q4.md`). Les feux de 2026 ne seront publiés qu'en 2027 : seules les interventions du SDIS (#41) permettraient de vérifier cette saison dès maintenant.

## 6. 2026 vue par la Météo des forêts

Les [archives de la Météo des forêts](https://www.data.gouv.fr/datasets/archives-de-la-meteo-des-forets) sont la seule source complète pour 2026 : un bulletin par jour et par département, du 28 mai au 5 octobre 2026. C'est un niveau de danger, pas un nombre de feux : il ne remplace pas la BDIFF 2026, mais il décrit la saison. Le jeu contient aussi des « données expertisées » (vérifié le 07/12/2026) : un seul bulletin d'exemple, du 22/05/2024, et les contours des départements. Rien de plus pour 2026.

### Une saison sans commune mesure avec 2024 et 2025

À fenêtre égale (4 juin - 30 septembre, la période publiée les trois années) :

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Grand Est, jours × département « modéré » ou plus | 0 | 69 | **683** |
| Grand Est, jours × département « élevé » ou plus | 0 | 2 | **118** |
| France, département médian, jours « modéré » ou plus | 1 | 25 | **74** |
| Bas-Rhin, jours « modéré » ou plus (rang sur 96) | 0 (59e) | 5 (87e) | **54 (78e)** |

- tous les départements du Grand Est ont entre 50 (Vosges) et 93 (Marne) jours « modéré » ou plus en 2026
- le niveau « très élevé » apparaît pour la première fois dans le Grand Est : le 30 juillet 2026, en Meurthe-et-Moselle et en Moselle
- le Bas-Rhin reste parmi les départements les moins exposés de France, même en 2026 : son premier jour « modéré » tombe le 31 mai, le dernier le 30 septembre, avec 19 jours en juillet et 19 en août
- la saison 2026 a aussi débordé de la fenêtre habituelle : 11 jours × département « modéré » ou plus dans le Grand Est fin mai et début octobre

### Le FWI et le niveau officiel disent la même chose en 2026

FWI médian du département selon le niveau officiel du jour, Grand Est, jours où les deux existent (le FWI s'arrête au 31 août 2026) :

| Niveau | 2025 | 2026 |
|---|---|---|
| faible | 3,8 | 8,9 |
| modéré | 24,4 | 29,0 |
| élevé | 36,5 | 44,2 |
| très élevé | | 69,3 (2 jours) |
| corrélation de rang FWI / niveau | 0,37 | **0,84** |

En 2024, tous les jours sont « faible » : pas de corrélation calculable. En 2026, avec une saison qui couvre tous les niveaux, le classement des jours par FWI et par niveau officiel est presque le même. Notre seuil de 23,0 tombe entre le FWI médian d'un jour « faible » et celui d'un jour « modéré » : c'est bien un seuil de niveau « modéré » bas, comme le dit la réponse au SDIS.

### Le niveau annoncé deux jours avant est fiable

Chaque bulletin donne le niveau du lendemain (J1) et celui du surlendemain (J2). Le nettoyage ne garde que J1. En comparant, pour un même jour, le J2 annoncé deux jours avant et le J1 annoncé la veille (Grand Est) :

| | 2025 | 2026 |
|---|---|---|
| jours « modéré » ou plus en J1 | 69 | 693 |
| dont déjà annoncés en J2 | 46 (67 %) | **597 (86 %)** |
| annoncés en J2 mais pas confirmés en J1 | 12 | 17 |
| même niveau en J1 et en J2 | 97 % | 88 % |

Les 693 jours de ce tableau couvrent toute la saison publiée (28 mai au 5 octobre), alors que les 683 du premier tableau s'arrêtent à la fenêtre commune (4 juin - 30 septembre). Les bulletins bruts passent par les mêmes règles que le nettoyage (M2 à M4 de `regles.md`).

Dans une saison chargée comme 2026, le SDIS pouvait préparer le renfort deux jours avant pour 86 % des jours à risque, avec très peu de fausses annonces. C'est utile pour la limite que nous écrivions : le FWI de nos tests est calculé avec la météo observée, alors que le SDIS décide sur une prévision.

## 7. Limites

- **13 années** pour la corrélation, dont 4 manquent au milieu (2010-2013).
- **Les feux de végétation des SIS** comptent aussi les feux de champs, de talus et de broussailles : ce ne sont pas seulement des feux de forêt.
- **La Météo des forêts** n'a que 3 saisons, dont une (2024) sans aucun jour au-dessus de « faible » dans le Grand Est : les comparaisons entre ses années reposent surtout sur 2025 et 2026.
- **Le FWI moyen d'une saison** résume des jours très différents : deux saisons au même FWI moyen peuvent avoir des pics différents. C'est pour ça que les jours au-dessus du seuil sont donnés à côté.

## Refaire le calcul

```
python -m src.nettoyage
python -m src.annees
python -m unittest tests.test_annees tests.test_annees_meteo
```
