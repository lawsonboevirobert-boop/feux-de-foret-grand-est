# Marges d'erreur des KPI et critères RACER

Pour l'équipe, état au 07/12/2026 (#114). Calculs refaits par `python -m src.marges`, détail dans [`marges/marges.csv`](marges/marges.csv).

## 1. En bref

- Chaque KPI du jeu v0 était donné sans marge d'erreur, alors qu'il repose sur peu de départs. Le critère « Robust » de RACER demande de savoir de combien le chiffre bougerait avec d'autres saisons.
- **Mon KPI** (taux de départs couverts) vaut 19 %, mais avec une marge **de 9,5 % à 28,8 %**. L'objectif de 23 % est à l'intérieur : avec 123 départs sur 3 saisons, un gain de 5 départs ne se distingue pas du hasard. C'est la vraie limite du test de H3, en plus du nombre de jours.
- **Le résultat de Franck est solide** : −10 %, entre −21 % et −2 %, et aucun des 10 000 tirages n'atteint le +20 % visé. Le seuil propre au 67 n'apporte rien, quelles que soient les saisons tirées.
- **Denis** : 60 %, entre 50 % et 69 %. La borne basse touche le seuil de 50 % qui réfuterait H2 : le chiffre tient, mais de peu.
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
| Denis | part involontaire parmi les causes connues (Grand Est) | 60 % (58 sur 97) | 50 % à 69 % | **50 % à 69 %** | la part involontaire est en tête dans toute la marge, mais la borne basse touche 50 % |
| Franck | écart seuil propre / seuil régional (67, test 2017-2025) | −10 % (35 contre 39 sur 63) | | **−21 % à −2 %** | jamais positif : la conclusion « garder le seuil régional » tient |

## 4. Ce que ça change pour RACER

| Critère | Avant | Ce qui est fait | Ce qui reste |
|---|---|---|---|
| **Relevant** | les 4 KPI répondent chacun à une décision du SDIS | rien à changer | |
| **Accepted** | « à valider avec le SDIS » sur les 4 fiches | atteint par construction, sans attendre de réponse (ci-dessous) | |
| **Credible** | règles et critères fixés avant le calcul | chaque valeur de départ est maintenant donnée avec sa marge | |
| **Easy** | un comptage par KPI | `python -m src.marges` refait les marges en une commande | |
| **Robust** | « fragile sur le 67 », sans chiffre | la fragilité est chiffrée : marge à côté de chaque valeur, garde-fou commun dans le jeu v0 | plus de saisons : 2026 (publiée en 2027) puis 2027 |

Comment chaque KPI est acceptable par le SDIS sans qu'il ait à le valider :

- **Lawson** : l'unité est la sienne (des jours de renfort, ses niveaux de la Météo des forêts). La seule hypothèse, le budget de 20 jours, est écrite, et les résultats sont donnés pour 10, 20 et 30 jours : il lit la ligne de son budget
- **Firas** : la liste des 10 communes sort d'une règle écrite avant le calcul (nombre de départs, puis surface brûlée, puis code commune) : n'importe qui la refait et trouve la même liste
- **Denis** : les catégories de cause sont celles de la BDIFF, que le SDIS saisit lui-même ; le regroupement en leviers ne fait que réunir les deux causes involontaires
- **Franck** : la comparaison se fait au même nombre de jours de renfort, avec le même calage : le seuil propre et le seuil régional sont jugés à armes égales

Ce qui reste une hypothèse, et que le SDIS peut remplacer par son chiffre s'il le donne : son budget de jours et le coût d'une journée. Sans eux, tout reste en jours.

## 5. Ce que la marge ne règle pas

- **Couvert n'est pas évité.** Un départ couvert est parti un jour de renfort ; on ne sait pas si le renfort l'aurait éteint plus tôt. La marge dit seulement si le chiffre bougerait avec d'autres saisons.
- **Les années non renseignées de la BDIFF** ne sont pas dans le tirage : la marge ne voit pas la sous-saisie.
- **Pour réduire la marge**, il faut plus de saisons. C'est ce que dit déjà le plancher de 20 départs du jeu v0.

## Refaire le calcul

```
python -m src.nettoyage
python -m src.marges
python -m unittest tests.test_marges
```
