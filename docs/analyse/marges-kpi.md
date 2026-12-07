# Marges d'erreur des KPI et critères RACER

Pour l'équipe, état au 07/12/2026 (#114). Calculs refaits par `python -m src.marges`, détail dans [`marges/marges.csv`](marges/marges.csv), [`marges/robustesse.csv`](marges/robustesse.csv) et [`marges/robustesse_par_saison.csv`](marges/robustesse_par_saison.csv).

## 1. En bref

- Chaque KPI du jeu v0 était donné sans marge d'erreur, alors qu'il repose sur peu de départs. Le critère « Robust » de RACER demande de savoir de combien le chiffre bougerait avec d'autres saisons.
- **Mon KPI** (taux de départs couverts) vaut 19 %, mais avec une marge **de 9,5 % à 28,8 %**. L'objectif de 23 % est à l'intérieur : avec 123 départs sur 3 saisons, un gain de 5 départs ne se distingue pas du hasard. C'est la vraie limite du test de H3, en plus du nombre de jours.
- **Sur 9 saisons, mon KPI devient robuste.** Avec la règle recommandée par Q4, chaque saison de 2017 à 2025 est jugée avec un seuil qui ne l'a pas vue : 97 départs couverts sur 614 (15,8 %), marge **de 11,1 % à 20,8 %**, deux fois plus étroite. Dans les 8 variantes de calcul testées, la règle bat le hasard, borne basse comprise (partie 5).
- **Le résultat de Franck est solide** : −10 %, entre −21 % et −2 %, et aucun des 10 000 tirages n'atteint le +20 % visé. Le seuil propre au 67 n'apporte rien, quelles que soient les saisons tirées.
- **Denis** : 60 %, entre 49,5 % et 69,4 %. La borne basse passe juste sous le seuil de 50 % qui réfuterait H2 : la part involontaire reste en tête, mais on ne peut pas exclure qu'elle soit en dessous de la moitié.
- **Firas** : 27 %, entre 0 % et 50 %. Avec 11 départs, le chiffre ne se lit pas encore : c'est ce que dit déjà son plancher de 20 départs.
- Le critère « Accepted » ne dépend pas d'une validation du SDIS : il tient par la façon dont les KPI sont construits (partie 4).

## 2. Deux façons de calculer une marge

- **l'intervalle de Wilson** : la marge classique d'une part, si chaque départ était indépendant des autres ;
- **le bootstrap par jour** : on tire au hasard 10 000 fois des jours entiers (avec remise) et on recalcule la part. Les départs d'un même jour partagent la même météo et le même jour de renfort : ils ne sont pas indépendants. Cette marge-là en tient compte. C'est elle qu'on retient quand les deux diffèrent.

Les deux sont à 95 %. La graine du tirage est fixée : relancer donne exactement les mêmes bornes.

## 3. Les quatre KPI

| Fiche | KPI | Valeur de départ | Marge, Wilson | Marge, bootstrap par jour | Ce que ça veut dire |
|---|---|---|---|---|---|
| Lawson | taux de départs couverts (Grand Est, test 2023-2025) | 19 % (23 sur 123) | 12,8 % à 26,5 % | **9,5 % à 28,8 %** | l'objectif de 23 % est dans la marge : 3 saisons ne suffisent pas à prouver un gain de 20 % |
| Lawson | précision, garde-fou (jours de renfort avec un départ) | 74 % (14 sur 19) | **51 % à 88 %** | | une règle qui tomberait à 60 % ne serait pas forcément pire |
| Firas | part des départs dans les 10 secteurs (67, 2024-2025) | 27 % (3 sur 11) | 10 % à 57 % | **0 % à 50 %** | illisible sur 2 saisons : le plancher de 20 départs avait raison |
| Denis | part involontaire parmi les causes connues (Grand Est) | 60 % (58 sur 97) | 49,8 % à 69,0 % | **49,5 % à 69,4 %** | la part involontaire est en tête dans toute la marge, mais la borne basse passe juste sous 50 % |
| Franck | écart seuil propre / seuil régional (67, test 2017-2025) | −10 % (35 contre 39 sur 63) | | **−21 % à −2 %** | jamais positif : la conclusion « garder le seuil régional » tient |

## 4. Ce que ça change pour RACER

| Critère | Avant | Ce qui est fait | Ce qui reste |
|---|---|---|---|
| **Relevant** | les 4 KPI répondent chacun à une décision du SDIS | rien à changer | |
| **Accepted** | « à valider avec le SDIS » sur les 4 fiches | atteint par construction, sans attendre de réponse (ci-dessous) | |
| **Credible** | règles et critères fixés avant le calcul | chaque valeur de départ est maintenant donnée avec sa marge | |
| **Easy** | un comptage par KPI | `python -m src.marges` refait les marges en une commande | |
| **Robust** | « fragile sur le 67 », sans chiffre | marge à côté de chaque valeur ; KPI principal jugé sur 9 saisons et 614 départs (marge ±5 points) ; conclusion stable dans 8 variantes de calcul (partie 5) | plus de saisons pour resserrer encore : 2026 (publiée en 2027) puis 2027 |

Comment chaque KPI est acceptable par le SDIS sans qu'il ait à le valider :

- **Lawson** : l'unité est la sienne (des jours de renfort, ses niveaux de la Météo des forêts). La seule hypothèse, le budget de 20 jours, est écrite, et les résultats sont donnés pour 10, 20 et 30 jours : il lit la ligne de son budget
- **Firas** : la liste des 10 communes sort d'une règle écrite avant le calcul (nombre de départs, puis surface brûlée, puis code commune) : n'importe qui la refait et trouve la même liste
- **Denis** : les catégories de cause sont celles de la BDIFF, que le SDIS saisit lui-même ; le regroupement en leviers ne fait que réunir les deux causes involontaires
- **Franck** : la comparaison se fait au même nombre de jours de renfort, avec le même calage : le seuil propre et le seuil régional sont jugés à armes égales

Ce qui reste une hypothèse, et que le SDIS peut remplacer par son chiffre s'il le donne : son budget de jours et le coût d'une journée. Sans eux, tout reste en jours.

## 5. Robustesse du KPI principal

### Jugé sur 9 saisons au lieu de 3

Le test de H3 jugeait le KPI sur 3 saisons (2023-2025, 123 départs). Q4 (#103) a figé, avant le calcul, une règle qui se juge saison par saison : avant chaque saison de 2017 à 2025, le seuil de FWI est recalé sur les 11 saisons précédentes pour viser 20 jours, puis plafonné à 20 jours. Chaque saison est jugée avec un seuil qui ne l'a pas vue : c'est une validation glissante, sur 9 saisons et 614 départs.

| | 3 saisons (test de H3) | 9 saisons (règle de Q4) |
|---|---|---|
| départs couverts | 23 sur 123 (18,7 %) | 97 sur 614 (15,8 %) |
| marge à 95 % | 9,5 % à 28,8 % | **11,1 % à 20,8 %** |
| jours de renfort | 19 | 131, jamais plus de 20 dans une saison |
| gain sur le hasard | × 7,2 | × 2,7 (× 1,9 avec la borne basse) |

La marge est deux fois plus étroite. Le taux est un peu plus bas parce que la règle de Q4 tient le budget toutes les saisons, alors que le seuil fixe de H3 déclenche plus de jours les saisons chaudes.

### La conclusion ne change pas avec les choix de calcul

Chaque ligne change un seul choix. La conclusion tient si la règle bat le hasard, borne basse comprise :

| Variante | Départs couverts | Marge | Gain (borne basse) |
|---|---|---|---|
| référence (règle de Q4, 9 saisons) | 97 sur 614 (15,8 %) | 11,1 % à 20,8 % | × 2,7 (× 1,9) |
| FWI sans pondération par la forêt | 103 sur 614 (16,8 %) | 11,8 % à 22,1 % | × 2,8 (× 2,0) |
| sans les Vosges (la moitié des feux saisis) | 61 sur 291 (21,0 %) | 13,4 % à 29,1 % | × 3,5 (× 2,3) |
| sans 2020 ni 2022 (les deux étés qui pèsent le plus) | 32 sur 265 (12,1 %) | 7,0 % à 17,8 % | × 2,3 (× 1,3) |
| saison seule (mars à octobre) | 97 sur 582 (16,7 %) | 11,8 % à 21,9 % | × 2,8 (× 2,0) |
| budget de 10 jours par saison | 56 sur 614 (9,1 %) | 5,0 % à 13,8 % | × 3,3 (× 1,8) |
| budget de 30 jours par saison | 137 sur 614 (22,3 %) | 16,9 % à 27,9 % | × 2,4 (× 1,8) |
| Bas-Rhin seul (information) | 19 sur 63 (30,2 %) | 18,0 % à 42,9 % | × 5,1 (× 3,0) |

- **8 variantes sur 8** battent le hasard, borne basse comprise. La conclusion « déclencher sur le FWI » ne dépend ni de la pondération, ni des Vosges, ni des deux grands étés, ni du budget.
- **La variante la plus fragile** est celle sans 2020 ni 2022 (× 1,3 avec la borne basse) : sans les étés chauds, il reste peu de jours vraiment dangereux à attraper.
- **Les Vosges ne font pas le résultat.** Sur 3 saisons, les retirer faisait tomber le taux à 11 % ; sur 9 saisons, il monte à 21 %. La crainte venait de la petite taille du test court.
- **Le taux change avec le budget** (9 % à 22 %), c'est attendu : il se lit toujours avec les jours de renfort, comme le dit la fiche.

### Saison par saison

| Saison | Seuil de FWI | Jours de renfort | Départs | Couverts |
|---|---|---|---|---|
| 2017 | 14,1 | 20 | 16 | 1 |
| 2018 | 14,2 | 20 | 8 | 1 |
| 2019 | 16,2 | 20 | 48 | 2 |
| 2020 | 17,8 | 20 | 175 | 22 |
| 2021 | 19,6 | 0 | 70 | 0 |
| 2022 | 19,4 | 20 | 174 | 43 |
| 2023 | 20,0 | 20 | 55 | 17 |
| 2024 | 20,6 | 0 | 10 | 0 |
| 2025 | 20,4 | 11 | 58 | 11 |

Une saison seule ne se lit pas : de 0 (2021, 2024, saisons humides sans jour au-dessus du seuil) à 43 départs couverts (2022). Le KPI se lit sur plusieurs saisons, c'est la règle du plancher de 20 départs.

### La règle de lecture

- deux valeurs dont les marges se chevauchent ne se distinguent pas (19 % et 23 % sur 3 saisons, par exemple)
- une décision se juge sur la borne basse : déclencher sur le FWI reste mieux que le hasard même dans le pire cas plausible

## 6. Ce que la marge ne règle pas

- **Couvert n'est pas évité.** Un départ couvert est parti un jour de renfort ; on ne sait pas si le renfort l'aurait éteint plus tôt. La marge dit seulement si le chiffre bougerait avec d'autres saisons.
- **L'incertitude du calage** (remarque de Franck sur #115) : les seuils sont calés une fois sur les années de calage, puis pris tels quels. La marge ne compte que le hasard des départs jugés, pas celui des années qui ont servi à caler. La vraie marge est donc un peu plus large ; la validation glissante sur 9 saisons (partie 5) en tient compte en partie, puisque le seuil y change chaque saison.
- **Les années non renseignées de la BDIFF** ne sont pas dans le tirage : la marge ne voit pas la sous-saisie.
- **Pour réduire la marge**, il faut plus de saisons. C'est ce que dit déjà le plancher de 20 départs du jeu v0.

## Refaire le calcul

```
python -m src.nettoyage
python -m src.marges
python -m unittest tests.test_marges tests.test_marges_robustesse
```
