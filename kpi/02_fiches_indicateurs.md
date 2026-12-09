# Fiches indicateurs (UE01.B, séance 2)

Une partie par membre, sur son objectif. Le jeu d'indicateurs v0 du groupe est à la fin.

## Firas : où concentrer les moyens (Q1)

### Objectif (rappel)

- **La question, la décision, les trois formulations, l'objectif SMART et la valeur de départ :** dans [diagnostic et objectifs](01_diagnostic_objectifs.md#firas), partie 2, Firas. En bref : les communes régulières (des départs sur au moins 2 saisons), classées avant la saison, reçoivent au moins 27 % des départs du 67 sur 2026 et 2027 cumulées, en couvrant au plus 10 % du département. Valeur de départ : 27 % (3 sur 11 en 2024-2025)
- **marge d'erreur de la valeur de départ : de 0 % à 50 %** (à 95 %, en tirant 10 000 fois des jours entiers ; de 10 % à 57 % avec l'intervalle de Wilson). Sur 11 départs, le taux ne se lit pas : c'est pour ça que l'objectif porte sur 2026 et 2027 cumulées, avec le plancher de 20 départs ([marges des KPI](../docs/analyse/marges-kpi.md), #114)
- **comment la valeur de départ a bougé :**
  - au départ j'avais écrit 40 % sur une valeur de 42 %. Elle était fausse : pas de règle pour les égalités, et des feux hors saison comptés (voir la relecture de #60). Je garde la valeur obtenue avec la règle écrite avant le calcul, même si elle est plus basse
  - puis 33 % (4 sur 12) : le 2e feu de Haguenau du 13/08/2025 était compté. C'est un doublon probable (même commune, date, heure et surface, règle B3), repéré par le nettoyage dans `feux.csv` (#66). Sans lui : 3 sur 11 = 27 %. La liste des 10 communes ne change pas
  - puis, le 09/12, la règle de classement change après la relecture du prof : on classe sur le nombre de saisons avec un départ, plus sur le nombre de départs. Strasbourg avait 4 départs, tous en 2022 et de quelques m² : ce n'est pas un risque qui revient. Seules les communes avec des départs sur au moins 2 saisons entrent. Classées sur 2020-2023, elles sont 4 (Haguenau, Plaine, Mertzwiller, Kutzenhausen) et reçoivent les mêmes 3 départs sur 11 (27 %), pour 4,6 % de la surface au lieu de 8,3 %. Cette règle a été écrite après avoir vu 2024-2025 : le test n'est pas aveugle, il faudra la juger sur 2026 et 2027

### Indicateur principal : part des départs dans les secteurs prioritaires

| | |
|---|---|
| Numérateur | nb de départs de feu de la saison, dans le Bas-Rhin, dont la commune est dans la liste des communes régulières, faite avant la saison |
| Dénominateur | nb de départs de feu de la saison dans le Bas-Rhin |
| Unité | % |
| Paramètres | le nombre minimum de saisons avec un départ (2 depuis le 09/12 ; avant, K = 10 communes) ; la période qui sert à classer (2020-2023 pour la valeur de départ, 2020-2025 pour 2027) ; l'unité de secteur (commune, ou plus tard maille FWI ou massif) ; ce qu'on appelle un départ (tous les feux de la BDIFF, ou seulement ceux de 1 ha ou plus) |
| Saison | seulement les départs du 1er mars au 31 octobre, pour classer comme pour mesurer. 5 des 83 feux du 67 sont hors saison (février 2008, janvier et février 2022, février 2023) : ils ne comptent pas |
| Règle de classement | depuis le 09/12 : 1) nb de saisons avec au moins un départ sur la période de classement, au moins 2 pour entrer dans la liste ; 2) à égalité, la plus grande surface brûlée ; 3) s'il reste une égalité, le code commune (ordre croissant). Avant : le nb de départs à la place du nb de saisons, et les 10 premières communes |
| Point important | la liste est fixée **avant** la saison mesurée. Si on classe et on mesure sur les mêmes années, le chiffre est toujours flatteur (voir les écartés) |
| Propriétaire | au SDIS 67, le service qui place les moyens fixes (guet, patrouilles) avant la saison (supposé, à confirmer, #41). Il refait la liste des communes régulières avant chaque saison et mesure la part à la fin de la saison |
| Périmètre | Bas-Rhin (514 communes au COG 2026) |
| Période | saison (1er mars au 31 octobre), comme le KPI du seuil |
| Granularité | une commune |
| Fréquence | une fois par saison. La liste est revue avant chaque saison |

Pourquoi la règle des égalités comptait : avec l'ancien top 10, sur 2020-2023, 7 communes avaient au moins 2 départs, puis 29 communes en avaient 1 chacune. Les 3 dernières places se jouaient entre ces 29 : sans règle, on pouvait trouver n'importe quelle valeur entre deux extrêmes. Avec la règle du 09/12, toutes les communes qui ont au moins 2 saisons entrent dans la liste. Les égalités ne changent plus qui est dedans, seulement l'ordre : sur 2020-2023, les 4 communes ont 2 saisons chacune et la surface brûlée les range.

### Changer un paramètre : K = 10 → K = 20 (avec l'ancienne règle)

| | K = 10 | K = 20 |
|---|---|---|
| Valeur sur 2024-2025 (classement 2020-2023) | 3/11 = 27 % | 3/11 = 27 % |
| Même calcul si on classe et mesure sur toute la période (78 départs en saison) | 34/78 = 44 % | 46/78 = 59 % |
| Surface du département couverte (classement 2020-2023) | 8,3 % | 11,8 % |

- **Ce qui change :** la surface à couvrir, donc le coût (+ 42 %), et la valeur « flatteuse » sur toute la période (44 → 59 %)
- **Ce qui ne change pas :** la valeur hors échantillon. Passer à 20 communes n'attrape aucun départ de plus en 2024-2025
- **Décision :** on garde K = 10. Doubler les secteurs coûte plus cher sans rien couvrir de plus. Il faudra le revérifier quand on aura plus de saisons

### Source et faisabilité

- **Source :** BDIFF, export Grand Est 2006-2025 (`python -m src.recuperation bdiff`), nettoyé dans `data/processed/feux.csv` (`python -m src.nettoyage`, #37). Voir la [fiche BDIFF](../docs/sources/fiche-bdiff.md)
- **Champs :** `Département`, `Code INSEE`, `Année`, `Date de première alerte`, `Surface parcourue (m2)` (pour les égalités et le KPI secondaire). Pour le garde-fou : la surface des communes (geo.api.gouv.fr, COG 2026)
- **Lignes utilisables :** 84 feux sur 84 dans le Bas-Rhin (code commune, date et surface remplis à 100 %). 1 doublon probable retiré (règle B3, Haguenau le 13/08/2025), donc 83 feux, dont 78 en saison. Les codes existent tous dans le COG 2026, il n'y a rien à convertir
- **Mais** seulement 8 années renseignées sur 20 (2007, 2008, 2011, 2020, 2022 à 2025, règle P1). Les autres sont « non renseigné », jamais « 0 feu ». Et peu de feux par saison : 22 en 2020, 26 en 2022, 1 en 2023, 1 en 2024, 10 en 2025
- **La liste 2027 (règle du 09/12)**, classée sur 2020-2025 : Haguenau (3 saisons, 8 départs, 12,4 ha), puis Plaine, Niederbronn-les-Bains, Mertzwiller et Kutzenhausen (2 saisons chacune). 5,3 % de la surface du département
- **L'ancienne liste classée sur 2020-2023** (49 départs en saison) : Haguenau 5, Strasbourg 4, Mertzwiller 3, Plaine 2, Kutzenhausen 2, Saulxures 2, Albé 2, puis à 1 départ : Weislingen et Wissembourg (1,5 ha chacune), Haegen (1 ha, à égalité avec Lohr, départagées par le code commune ; aucune des deux n'a de feu en 2024-2025, donc ce choix ne change pas le KPI)
- **Les 11 départs de 2024-2025 :** Haguenau 3 (dans la liste), et 8 hors liste : Saverne 2, Niederbronn-les-Bains, Rothbach, Wingen-sur-Moder, Wangenbourg-Engenthal, Mutzig, Obersteinbach
- **Calcul :** `pandas`, quelques lignes. Il tournera sur la table `feux.csv` du nettoyage (#37)

### Proxy et biais

| Terme voulu | Proxy | Biais | Sens |
|---|---|---|---|
| tous les départs de feu | les feux saisis dans la BDIFF | sous-saisie : 12 années vides dans le 67, alors que les SIS comptent des centaines d'interventions feux de végétation par an. Si la saisie est meilleure dans certaines forêts (domaniales, ONF), elles ressortent en tête | **surestime** la concentration |
| un secteur (massif, zone d'intervention) | la commune | une grande commune boisée (Haguenau, 18 000 ha de forêt autour) a plus de feux juste parce qu'elle est grande | **surestime** l'intérêt des grandes communes. D'où le garde-fou en surface |
| le lieu du départ | la commune de la fiche | un feu en lisière peut être noté dans la commune voisine (Haguenau / Mertzwiller) | flou, dans les deux sens |
| une commune à risque | une commune avec des départs sur au moins 2 saisons | deux tout petits feux sur deux saisons suffisent à faire entrer une commune (Kutzenhausen : 0,05 ha brûlé en tout ; Mertzwiller : 0,11 ha) | **surestime** le risque de ces communes |

### RACER

- **Relevant :** il dit directement si des moyens fixes sur quelques communes auraient été au bon endroit
- **Accepted :** « part des départs dans les communes prioritaires » est simple à comprendre, mais la liste de communes est à valider avec le SDIS 67, qui connaît ses massifs
- **Credible :** oui, maintenant que K, la période de classement, la saison et la règle des égalités sont écrits avant le calcul. Sans la règle des égalités, deux personnes pouvaient trouver deux valeurs différentes sur les mêmes données
- **Easy :** oui, une fois `feux.csv` prêt : un comptage. La surface des communes est publique
- **Robust :** fragile avec peu de feux. Avec la liste 2020-2023 : 2024 donne 0 sur 1 (le seul feu est à Niederbronn-les-Bains, hors liste), 2025 donne 3 sur 10. Une saison seule ne se lit pas (voir le seuil plancher). La marge de la valeur de départ va de 0 % à 50 % : il faut au moins 20 départs avant de conclure

### Référence, bruit et seuil d'alerte (Q1)

Même méthode que tout le jeu ([journal](decisions.md), 08/12). Pour mon KPI, une saison se lit si le Bas-Rhin a au moins 20 départs de mars à octobre (plancher du jeu). Comptage sur `feux.csv`, le même que `python -m src.bruit` ([`bruit.csv`](../docs/analyse/bruit/bruit.csv)) :

| Saison | Départs du 67, mars à octobre | Se lit ? |
|---|---|---|
| 2020 | 22 | oui, mais elle sert à classer la liste |
| 2021 | - | non : année non renseignée dans la BDIFF (règle P1) |
| 2022 | 26 | oui, mais elle sert à classer la liste |
| 2023 | 1 | non |
| 2024 | 1 | non |
| 2025 | 10 | non |

- **Référence :** la valeur de départ, 27 % (3 départs sur 11), sur 2024 et 2025 cumulées avec la liste classée sur 2020-2023. Je l'ai fixée avant de regarder le bruit, et jamais sur une saison seule
- **Historique retenu :** 2020-2025, la même période que celle qui classe la liste de 2027
- **Bruit : non estimable.** Il faudrait au moins 3 variations entre saisons lisibles qui se suivent. Je n'ai que 2020 et 2022, qui ne se suivent pas. Et ces deux années servent à classer les communes : un bruit mesuré dessus serait flatteur, puisque la liste est faite pour elles
- **Seuil d'alerte : pas de seuil.** Mon objectif cumule déjà 2026 et 2027 (et la saison suivante tant qu'on n'a pas 20 départs). La seule mesure du hasard, c'est la marge d'erreur de la valeur de départ : de 0 % à 50 %
- **L'écart visé dépasse-t-il le bruit ?** Mon objectif ne vise pas un écart : il demande que la liste tienne sur des saisons nouvelles, au moins 27 %. Le bruit n'est pas mesurable et la marge va de 0 % à 50 % : sur une saison du 67, aucun écart ne se lit. C'est pour ça que l'objectif se juge sur des saisons cumulées, avec au moins 20 départs

### Garde-fou : part du département couverte par les secteurs prioritaires

- **Formule :** surface des communes régulières ÷ surface du Bas-Rhin (479 427 ha)
- **Valeur de départ :** 4,6 % avec les communes régulières classées sur 2020-2023 (8,3 % avec l'ancien top 10, 9,1 % sur toute la période)
- **Pourquoi lui :** il ne mesure pas les feux, il mesure le coût. Si on monte K pour faire monter le KPI, il monte aussi. Sa limite : au plus 10 %
- **Avec lui :**
  - **volume :** le nombre de départs de la saison est toujours affiché à côté du taux
  - **seuil plancher :** en dessous de 20 départs, on ne lit pas le taux d'une saison seule, on cumule les saisons
  - **règle fixée à l'avance :** K, la période de classement, la saison, la définition d'un départ et la règle des égalités sont dans cette fiche avant de calculer

### Détournement (K4)

- **Par qui :** celui qui présente les résultats au SDIS (nous, ou plus tard le service qui suit le chiffre), sans mauvaise foi
- **Comment :** classer les communes sur les mêmes années que celles où on mesure, et baisser le minimum à 1 saison
- **Effet :** le KPI passe de 27 % à 100 % (les 60 départs de 2020-2025 tombent dans la liste, puisque la liste est faite avec eux). On croit les feux très concentrés et on fige des moyens sur 42 communes, 18,6 % du département. Avec l'ancien top 10, la même triche (monter K à 20) donnait 59 %, sans couvrir un seul départ de plus
- **Garde-fou :** la surface couverte (4,6 % avec les communes régulières ; de 8,3 % à 12,4 % avec l'ancien top 10 selon K, au-dessus de la limite de 10 %), la règle « classement avant la saison » et la règle des égalités écrite à l'avance
- **Risque résiduel :**
  - les feux qui ne sont pas dans la BDIFF : le garde-fou ne voit pas la sous-saisie
  - un secteur prioritaire où la prévention a marché a moins de feux, puis sort du classement l'année suivante. Le chiffre baisse alors que le dispositif a fonctionné
  - un classement de communes peut stigmatiser un territoire : on parle de « secteurs prioritaires », pas de « communes à problème »

### Pre-mortem

On est fin 2027, le SDIS a mal placé ses moyens à cause de cet indicateur. Pourquoi ?

| # | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Le classement reflète où on saisit les feux, pas où ils partent (sous-saisie de la BDIFF) : des secteurs actifs ne sont jamais prioritaires | forte | forte | contrôle par échantillon : comparer le classement aux interventions du SDIS 67 (#41) et aux détections FIRMS 2026 (feu de Haguenau du 12/08 bien vu). Un secteur actif dans ces sources et absent du classement est relu à la main |
| 2 | Décision prise sur trop peu de feux : une saison à 1 ou 2 départs fait passer le taux de 0 à 100 % (2023 et 2024 : 1 départ chacune) | forte | moyenne | seuil plancher (20 départs minimum, sinon on cumule) et volume affiché à côté du taux |
| 3 | Les feux changent de place (nouvelle zone touristique, sécheresse sur un autre massif) et la liste a un an de retard. En 2025, 7 des 10 départs sont hors de la liste 2020-2023 | moyenne | moyenne | revoir la liste avant chaque saison, et suivre la part des départs hors secteurs prioritaires en cours de saison |

### Rôle de chaque indicateur

| Indicateur | Rôle | Pourquoi |
|---|---|---|
| Part des départs dans les K communes prioritaires (classées avant la saison) | KPI principal | répond à la décision « moyens fixes ou mobiles » |
| Part de la surface brûlée dans les communes prioritaires | KPI secondaire | 21 feux de 1 ha ou plus dans le 67 en saison : ce sont eux qui coûtent. Valeur de départ : 28 % (2,9 ha sur 10,1 ha en 2024-2025). Il dit si les secteurs prioritaires sont aussi ceux des gros feux |
| Part du département couverte par les communes prioritaires | garde-fou | mesure le coût, pas les feux. Monte si on gonfle K |
| Nombre de départs de la saison, années non renseignées | contexte | dit si le taux est lisible, ne guide pas l'action |
| Concentration calculée sur toute la période (top 10 = 44 %, top 20 = 59 %) | écarté | classe et mesure sur les mêmes feux, donc toujours flatteur. Si elle double, personne ne fait rien de différent : métrique de vanité |
| Nombre de communes touchées par an | écarté | dépend surtout du nombre de feux saisis. Aucune décision ne change avec sa valeur |

Lien avec le KPI du seuil (branche `docs/40-seuil-et-kpi`) : lui dit **quand** renforcer, celui-ci **où**. Les deux se lisent ensemble.

Chiffres recalculés le 20/11/2026 sur `feux.csv` (736 feux dont 1 doublon probable ; 83 dans le 67, 78 en saison). Règle des égalités ajoutée après la relecture de Denis (#60), doublon de Haguenau retiré après sa relecture de #66.

## Denis : sur quoi mettre la prévention (Q2)

### Objectif (rappel)

- **Question (Q2) :** quelle part des départs de feu a une cause humaine, et laquelle ?
- **Décision du SDIS :** quelle part du budget va à la prévention, et sur quel levier
- **Objectif SMART :** d'ici le rendu du 11/12/2026, montrer sur les départs du Grand Est 2006-2025 de cause connue que la cause involontaire reste au-dessus de 50 % dans chaque sous-ensemble fixé à l'avance, avec le taux de cause renseignée à côté. Détail dans [kpi/01](01_diagnostic_objectifs.md)
  - valeur de départ : **60 %** (58 sur 97 causes connues)
  - marge d'erreur de la valeur de départ : **de 49,5 % à 69,4 %** (à 95 %, en tirant 10 000 fois des jours entiers, car les feux d'un même jour ne sont pas indépendants ; 49,8 % à 69,0 % avec l'intervalle de Wilson ; `python -m src.marges`, [marges des KPI](../docs/analyse/marges-kpi.md), #114). La borne basse passe juste sous 50 % : la cause involontaire reste la première dans toute la marge, mais avec 97 causes connues on ne peut pas exclure qu'elle soit un peu en dessous de la moitié
  - pourquoi 50 % : au-dessus, la cause involontaire est majoritaire et la prévention vise d'abord les travaux et les particuliers. En dessous, le levier n'est pas clair

### Indicateur principal : part des départs de cause involontaire parmi les causes connues

| | |
|---|---|
| Numérateur | nb de départs de la période, dans la zone, dont la cause est « Involontaire (travaux) » ou « Involontaire (particulier) » |
| Dénominateur | nb de départs de la période, dans la zone, dont la cause est connue (`cause` différente de « inconnue ») |
| Unité | %, toujours affiché avec le nombre de causes connues et le taux de cause renseignée |
| Leviers | involontaire (travaux + particulier) ; malveillance ; accidentelle (rupture de ligne électrique, échappement de véhicule, d'après `definitions.pdf` de la BDIFF) ; naturelle (foudre) |
| Paramètres | le regroupement en leviers ; la zone (Grand Est, le 67 pour information) ; la période (2006-2025) ; le plancher (20 causes connues) ; nombre de départs ou surface brûlée |
| Point important | une cause vide reste « inconnue », jamais devinée (règle B9). Le doublon de Haguenau est retiré (B3) |
| Périmètre | Grand Est, 10 départements |
| Période | 2006-2025, année entière (comme Lawson ; Firas compte la saison mars-octobre) |
| Granularité | par département ou par année, jamais la cause par commune (`regles.md`, partie 4) |
| Fréquence | une fois par an, quand la BDIFF de l'année d'avant est publiée |
| Propriétaire | au SDIS 67, le service prévention (supposé, à confirmer, #41) |

### Changer un paramètre : la zone, la taille et la période

| Sous-ensemble | Causes connues | Involontaire | Malveillance | Accidentelle | Naturelle |
|---|---|---|---|---|---|
| Grand Est 2006-2025 | 97 | 58 (60 %) | 19 (20 %) | 18 (19 %) | 2 (2 %) |
| sans les Ardennes | 67 | 38 (57 %) | 11 (16 %) | 17 (25 %) | 1 (1 %) |
| feux de 1 ha ou plus | 36 | 21 (58 %) | 6 (17 %) | 9 (25 %) | 0 |
| feux de moins de 1 ha | 61 | 37 (61 %) | 13 (21 %) | 9 (15 %) | 2 (3 %) |
| 2019-2025 | 80 | 50 (63 %) | 15 (19 %) | 13 (16 %) | 2 (3 %) |
| 2006-2018 | 17 | 8 (47 %) | 4 (24 %) | 5 (29 %) | 0 |
| 67 seul (information) | 13 | 5 (38 %) | 3 (23 %) | 5 (38 %) | 0 |

- **Ce qui change :** presque rien sur les sous-ensembles qui passent le plancher : entre 57 % et 63 %. Seul 2006-2018 descend à 47 %, mais avec 17 causes connues, sous le plancher
- **Ce qui ne change pas :** la cause involontaire est la première partout où on a assez de causes
- **Décision :** on garde le Grand Est 2006-2025 comme valeur de départ, et les sous-ensembles servent de test. Le 67 seul ne se lit pas : 13 causes

### Source et faisabilité

- **Source :** BDIFF, export Grand Est 2006-2025, nettoyé dans `data/processed/feux.csv` (#66). Voir la [fiche BDIFF](../docs/sources/fiche-bdiff.md)
- **Champs :** `cause` (la `Nature` de la BDIFF, « inconnue » si vide), `departement`, `annee`, `surface_parcourue_ha`, `doublon_probable`
- **Lignes utilisables :** 97 départs de cause connue sur 735 (13,2 %). C'est la vraie limite de Q2
- **Calcul :** un comptage en `pandas` sur `feux.csv`. Dans Power BI, c'est la mesure `Part involontaire (causes connues)` du tableau de bord de Lawson (#83), avec le même dénominateur

### Proxy et biais

| Terme voulu | Proxy | Biais | Sens |
|---|---|---|---|
| la cause de tous les départs | la cause des 13 % de départs où elle est saisie | les gros feux sont plus souvent renseignés : 17,6 % des feux de 1 ha ou plus ont une cause, contre 11,5 % des plus petits (surface moyenne 6,5 ha contre 1,5 ha) | flou : la répartition est celle des feux enquêtés. La cause vide n'est pas un manque au hasard (`regles.md`, partie 3), donc on ne l'étend pas aux 87 % |
| tous les départements pareil | les départements qui saisissent la cause | les Ardennes font 31 % des causes connues (30 sur 97) pour 9 % des feux ; les Vosges 3 % de causes renseignées (12 sur 368) | **surestime** le poids des Ardennes (plus de malveillance : 27 %) |
| la cause réelle | la cause écrite dans la fiche | la cause est souvent une présomption au moment de la saisie | flou |
| un levier de prévention | la catégorie de la BDIFF | « accidentelle » mélange lignes électriques et échappements de véhicules, qui ne se préviennent pas pareil | flou |

### RACER

- **Relevant :** il dit sur quel levier la prévention aurait le plus de prise. C'est la décision de Q2
- **Accepted :** les catégories sont celles de la BDIFF, que le SDIS saisit lui-même. Le regroupement en leviers ne fait que réunir les deux causes involontaires (travaux et particulier) : il n'y a rien à inventer ni à faire valider
- **Credible :** faible tant que 87 % des causes manquent. Il devient crédible seulement parce que la part involontaire tient dans tous les sous-ensembles qui passent le plancher, et parce qu'elle est donnée avec sa marge d'erreur
- **Easy :** oui, un comptage sur `feux.csv`
- **Robust :** moyen. Sur le Grand Est, la part tient entre 57 % et 63 % dans les sous-ensembles, mais la marge d'erreur va de 49,5 % à 69,4 % : avec 97 causes, la conclusion « l'involontaire est la première cause » tient, la conclusion « plus de la moitié » tient de justesse. Mauvais sur le 67 seul (13 causes) et avant 2019 (17 causes). Pour resserrer la marge, il faut plus de causes renseignées : c'est le garde-fou 1

### Garde-fous

- **Garde-fou 1, le taux de cause renseignée :** causes connues ÷ tous les départs, dans la même zone et la même période. Valeur de départ : 13,2 % sur le Grand Est (28 % sur 2023-2025 : 34 sur 123), 15,7 % dans le 67, 3,3 % dans les Vosges. Toujours affiché à côté du KPI. S'il baisse, le KPI devient moins fiable, même s'il ne bouge pas
- **Garde-fou 2, le plancher :** en dessous de 20 causes connues, on n'affiche pas de part, on écrit « à mesurer »
- **Garde-fou 3, sans le département le mieux saisi :** la même part sans les Ardennes (57 %). Si l'écart dépasse 10 points, c'est un département qui fait le chiffre

### Détournement (K4)

- **Par qui :** nous, en présentant Q2 au SDIS, sans mauvaise foi : on a envie d'une réponse nette
- **Comment :**
  - deviner les causes vides (par exemple tous les feux d'été en « involontaire ») pour avoir plus de lignes
  - choisir après coup le département ou la période qui donne le chiffre le plus net (Ardennes : 67 %)
  - compter « accidentelle » avec l'involontaire pour gonfler la part
- **Effet :** le SDIS met tout sur la sensibilisation alors que la répartition ne vaut que pour 13 % des feux
- **Garde-fou :** la règle B9 (jamais de cause devinée), les sous-ensembles et le regroupement fixés dans cette fiche avant le calcul, le taux de cause renseignée toujours affiché
- **Risque résiduel :**
  - les feux sans cause peuvent être d'un autre type (petits feux, écobuage non déclaré) : aucun garde-fou ne le voit avec la BDIFF seule
  - la surface brûlée par levier tient à 2 feux de la Meuse en 2019 (180 ha et 136 ha, involontaires) : on ne la donne qu'en secondaire

### Pre-mortem

On est fin 2027, le SDIS a mal ciblé sa prévention à cause de cet indicateur. Pourquoi ?

| # | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Les causes connues ne ressemblent pas aux inconnues : la prévention vise les travaux, alors que les petits feux sans cause venaient d'ailleurs | forte | moyenne | taux de cause renseignée affiché, comparaison par taille de feu, et les causes demandées au SDIS 67 (#41) |
| 2 | Le chiffre reflète les Ardennes, pas le Grand Est | moyenne | moyenne | garde-fou 3 (sans les Ardennes) |
| 3 | Le SDIS lit « 98 % de causes humaines » et conclut « tout à la prévention » sans choisir de levier | moyenne | faible | on affiche la répartition par levier, pas la part humaine (écartée ci-dessous) |

### Rôle de chaque indicateur

| Indicateur | Rôle | Pourquoi |
|---|---|---|
| Part des départs de cause involontaire parmi les causes connues | KPI principal | dit sur quel levier mettre la prévention |
| Répartition des causes connues par levier (malveillance, accidentelle, naturelle) | KPI secondaire | dit le 2e levier : malveillance (20 %) ou lignes électriques et routes (19 %) |
| Part de la surface brûlée par levier (causes connues) | KPI secondaire, fragile | involontaire : 568 ha sur 629 (90 %), mais 2 feux de la Meuse en 2019 en font 316 |
| Taux de cause renseignée | garde-fou | sans lui, le KPI a l'air solide alors qu'il porte sur 13 % des feux |
| Nombre de causes connues, et plancher de 20 | garde-fou | dit si le taux est lisible |
| Part des causes connues venant des Ardennes (31 %) | contexte | dit si un département fait le chiffre |
| Part d'origine humaine (tout sauf naturelle) : 95 sur 97 = 98 % | écarté | toujours près de 100 %, il ne départage aucun levier. S'il passe de 98 à 96 %, personne ne fait rien de différent |
| Part humaine calculée sur tous les départs (95 sur 735 = 13 %) | écarté | mélange « cause pas saisie » et « cause pas humaine ». C'est la mesure d'exemple du guide Power BI (`Part Origine Humaine %`), et la valeur « Humaine » n'existe pas dans la BDIFF : telle quelle, elle donnerait 0 |

Lien avec les autres fiches : Firas dit **où** renforcer, Lawson **quand**, celle-ci **contre quoi** faire de la prévention.

Chiffres recalculés le 21/11/2026 sur `feux.csv` (735 feux, sans le doublon de Haguenau, qui n'a pas de cause).

### Référence, bruit et seuil d'alerte de la part involontaire (séance 3)

La méthode, commune à tout le jeu, est dans le [journal](decisions.md) (08/12). Une saison est lisible pour ce KPI si elle a au moins 20 causes connues (plancher du jeu), ce qui est plus dur à atteindre que 20 départs.

Saison par saison, Grand Est, sur `feux.csv` (`python -m src.bruit`, détail dans [`series.csv`](../docs/analyse/bruit/series.csv)) :

| Saison | Départs | Causes connues (taux de cause renseignée) | Involontaire | Lisible |
|---|---|---|---|---|
| 2020 | 175 | 10 (5,7 %) | 5 sur 10 | non (10 causes) |
| 2021 | 70 | 7 (10,0 %) | 7 sur 7 | non (7 causes) |
| 2022 | 174 | 22 (12,6 %) | 15 sur 22 (68,2 %) | oui |
| 2023 | 55 | 8 (14,5 %) | 4 sur 8 | non (8 causes) |
| 2024 | 10 | 2 (20,0 %) | 1 sur 2 | non (10 départs, 2 causes) |
| 2025 | 58 | 24 (41,4 %) | 13 sur 24 (54,2 %) | oui |
| 2006-2025 cumulé | 735 | 97 (13,2 %) | **58 sur 97 (59,8 %)**, marge 49,5 % à 69,4 % | |

- **Référence :** le cumul 2006-2025, 60 % (58 sur 97). Une saison seule ne sert pas de référence : seules 2022 et 2025 sont lisibles, et elles ne se suivent pas
- **Historique retenu :** tout 2006-2025, cumulé. Couper à 2020-2025 comme les autres indicateurs ne laisserait que 73 causes, et toujours aucune paire de saisons lisibles qui se suivent
- **Bruit : non estimable.** La méthode du jeu demande au moins 3 variations entre saisons lisibles qui se suivent ; on n'en a aucune. La seule mesure du hasard est la marge d'erreur (49,5 % à 69,4 %)
- **Seuil d'alerte du KPI :** pas de seuil sur la part elle-même. On la lit sur le cumul, et elle ne se relit qu'à la publication d'une nouvelle saison de la BDIFF

**Le garde-fou, le taux de cause renseignée, a une tendance.** Il monte à chaque saison lisible en départs : 5,7 %, 10,0 %, 12,6 %, 14,5 %, puis 41,4 % en 2025. Il n'y a donc pas de période stable, ni de bruit au sens du cours.

- **Règle fixée ici :** deux années dont le taux de cause renseignée diffère de plus de 4,3 points (la plus forte variation de 2020 à 2023) ne se comparent pas sur la part involontaire : la différence peut venir de la saisie et pas des causes
- **Dernière lecture : alerte en 2025.** Le taux passe de 14,5 % (2023) à 41,4 % : 2025 apporte à elle seule 24 des 97 causes connues
- **Ce que l'alerte change :** on refait le KPI sans 2025. On trouve 61,6 % (45 sur 73) contre 59,8 % avec. La cause involontaire reste la première et au-dessus de 50 % : **la décision de Q2 ne change pas**
- **Ce qu'on surveille ensuite :** si la saisie des causes reste à ce niveau, les saisons à venir deviendront lisibles une par une, et le bruit deviendra estimable. Il faudra alors relire la référence sur les seules saisons à taux de cause comparable

## Lawson : à partir de quand renforcer (Q3, Q4)

Explication complète pour l'équipe : [le seuil et le KPI](../docs/analyse/seuil-et-kpi.md) (#56).

### Objectif (rappel)

- **Questions :** Q4 : pour chaque seuil, combien de jours de renfort, de départs couverts, de fausses alertes ? Q3 : une règle qui ajoute à l'indice le type de jour, l'historique du secteur et la part de résineux fait-elle mieux que l'indice seul ? Hypothèse H3 : la règle combinée couvre au moins 20 % de départs en plus que l'indice seul, à jours de renfort égaux
- **Décision du SDIS :** à partir de quand lancer le dispositif renforcé (patrouilles, guet), avec un budget qui limite le nombre de jours
- **Objectif :** avec le même nombre de jours de renfort, couvrir plus de départs de feu
- **Les trois formulations, l'objectif SMART, la valeur de départ et sa marge, le résultat du test :** dans [diagnostic et objectifs](01_diagnostic_objectifs.md), partie 2, Lawson. En bref : objectif non atteint, H3 non validée (#99), objectif clos le 07/12. On recommande la règle de Q4 (FWI seul, plafond de 20 jours), avec un objectif v1 sur la saison 2026 (point 6)

Ce que disent les données (diagnostic) :
- établi : dans le 67, de juin 2024 à août 2026 (les 335 jours où le FWI existe aussi), la Météo des forêts a donné 285 jours « faible », 44 « modéré », 6 « élevé », jamais « très élevé ». Un seuil à « élevé » ne déclenche presque jamais
- établi : 43 % des feux du Grand Est partent hors de juin à septembre, quand la Météo des forêts n'est pas publiée. Le FWI de Copernicus, lui, existe tous les jours
- établi : un seuil fixe ne tient pas le budget. Calé pour 20 jours sur 2006-2016, il en donne 44 par saison sur 2017-2025
- supposé : un budget de 20 jours de renfort par saison, à remplacer par le chiffre du SDIS (#41)

### Indicateur principal : taux de départs couverts

| | |
|---|---|
| Numérateur | nb de départs de feu de la période, dans la zone, survenus un jour de renfort |
| Dénominateur | nb de départs de feu de la période, dans la zone |
| Unité | %, toujours affiché avec le nombre de jours de renfort réellement utilisés |
| Jour de renfort | un jour de mars à octobre où le FWI moyen de la zone (pondéré par la forêt des communes, #91) dépasse le seuil. Le seuil est fixé **avant** la période mesurée : la valeur dépassée en moyenne 20 jours par saison sur les années de calage |
| Paramètres | la règle (FWI seul, ou règle combinée de H3) ; le budget visé (20 jours par saison, supposé) ; les années de calage et de test (2017-2022 et 2023-2025, fixées dans le journal le 19/11, avant le calcul) ; la zone (Grand Est, le 67 pour information) ; ce qu'on appelle un départ (tous les feux de la BDIFF, ou ceux de 1 ha ou plus) |
| Période | l'année entière. Les départs de novembre à février comptent au dénominateur : aucun renfort ne les couvre, et c'est une vraie limite du dispositif. Sur la seule saison (mars à octobre) : 23 sur 116 = 20 % |
| Périmètre | Grand Est (10 départements), le 67 pour information |
| Granularité | un jour × une zone |
| Fréquence | une fois par saison, à la fin de la saison. Le seuil est revu avant chaque saison |
| Gain sur le hasard | à afficher à côté : part des départs couverts ÷ part des jours de renfort dans la saison. FWI seul : × 7,2 |
| Propriétaire | au SDIS 67, le service qui déclenche le dispositif renforcé (supposé, à confirmer, #41). Il recale le seuil chaque hiver et mesure le taux à la fin de chaque saison |

Pourquoi il faut toujours lire le nombre de jours : le taux monte tout seul si la règle déclenche plus de jours. Avec le même FWI, passer de 6 à 13 jours par saison fait monter le taux de 19 % à 33 % sans que la règle soit meilleure (voir ci-dessous).

### Changer un paramètre : budget de 20 → 10 ou 30 jours par saison

FWI seul, calé sur 2017-2022, testé sur 2023-2025, Grand Est :

| | 10 jours | 20 jours | 30 jours |
|---|---|---|---|
| Seuil de FWI | 28,4 | 23,0 | 19,5 |
| Jours de renfort réels par saison | 2,0 | 6,3 | 13,3 |
| Départs couverts | 5 sur 123 = 4 % | 23 sur 123 = 19 % | 40 sur 123 = 33 % |
| Gain sur le hasard | × 5,0 | × 7,2 | × 6,0 |
| Précision | 67 % (4 jours sur 6) | 74 % (14 sur 19) | 57 % (23 sur 40) |
| Feux de 1 ha ou plus couverts | 1 sur 25 | 6 sur 25 | 11 sur 25 |

- **Ce qui change :** le taux, presque proportionnel au nombre de jours. La précision baisse quand on ajoute des jours, puisqu'on prend des jours de moins en moins risqués
- **Ce qui ne change presque pas :** le gain sur le hasard, entre × 5 et × 7. C'est la vraie qualité du FWI pour choisir les jours
- **Décision :** on garde 20 jours en attendant le budget du SDIS (#41), et on compare toujours les règles à jours égaux. Le budget est un choix du SDIS, pas un réglage pour faire monter le taux

### Source et faisabilité

- **Sources :**
  - BDIFF, export Grand Est 2006-2025, nettoyé dans `data/processed/feux.csv` (#66). Voir la [fiche BDIFF](../docs/sources/fiche-bdiff.md)
  - FWI de Copernicus, 2006-2025, par maille de 0,25° (`fwi_maille.csv`), ramené aux communes par la table commune → maille (#89) et pondéré par leur forêt (`fwi_moyen` de `jour_departement.csv`, #91). Voir la [fiche Copernicus](../docs/sources/fiche-copernicus-indices-danger.md)
  - Météo des forêts 2024-2026, seulement pour traduire le seuil en niveaux
  - pour la règle de H3 : jours fériés, calendrier scolaire, part de résineux de la BD Forêt
- **Champs :**
  - BDIFF : `Date de première alerte`, `Département`, `Code INSEE`, `Surface parcourue (m2)`
  - Copernicus : `fwi_moyen` de `jour_departement.csv` (à l'origine `fwinx` des fichiers NetCDF), et `surface_foret_ha` de `foret_commune.csv` pour la moyenne du Grand Est
  - Météo des forêts : `date` (+1 jour), `num_dep`, `niveau_j1`
- **Lignes utilisables :**
  - 735 feux sur 736 (1 doublon probable retiré, règle B3, Haguenau le 13/08/2025). Date et département remplis à 100 %
  - test 2023-2025 : 123 départs dans le Grand Est (55 en 2023, 10 en 2024, 58 en 2025), dont 13 dans le 67
  - le FWI est complet : un jour par maille, toute l'année
  - les années sans aucun feu saisi sont « non renseigné » (règle P1), jamais comptées à 0
- **Calcul :** `python -m src.h3 tester` (#99), sur les tables du pipeline (`feux_travail.csv`, `jour_departement.csv`, `foret_commune.csv`). Le FWI du Grand Est est la moyenne des départements pondérée par leur forêt

### Proxy et biais

| Terme voulu | Proxy | Biais | Sens |
|---|---|---|---|
| tous les départs de feu | les feux saisis dans la BDIFF | années vides, petits feux éteints vite qui ne sont pas saisis | flou. Si les feux non saisis tombent plutôt les jours calmes, le taux est **surestimé** |
| le niveau de danger sur lequel le SDIS décide | le FWI de Copernicus | ce n'est pas l'indice officiel, et il est calculé avec la météo observée, alors que le SDIS décide la veille sur une prévision | **surestime** ce qu'une règle réelle ferait |
| le danger dans le secteur du feu | le FWI moyen de la zone, pondéré par la forêt (Grand Est, ou le 67) | un jour peut être dangereux dans les Vosges et calme en Champagne | **sous-estime** ce que ferait une règle par secteur |
| des jours de renfort | des jours simulés au-dessus du seuil | personne n'a vraiment renforcé ces jours-là, et un renfort réel peut éviter des départs | flou |

### RACER

- **Relevant :** il dit directement combien de départs le dispositif renforcé aurait couverts, pour un nombre de jours donné. C'est la décision du seuil
- **Accepted :** oui, par construction, sans attendre de validation : l'unité (des jours de renfort) et les niveaux de la Météo des forêts sont ceux du SDIS ; la seule hypothèse, le budget de 20 jours par saison, est écrite partout, et les résultats sont donnés pour 10, 20 et 30 jours : le SDIS lit la ligne de son budget. Tout se recalcule depuis des sources publiques qu'il connaît (BDIFF, Météo des forêts, Copernicus)
- **Credible :** moyen à bon. La BDIFF a des trous et le FWI n'est pas l'indice officiel, mais le test porte sur des années qui n'ont pas servi au calage, fixées avant le calcul ; la valeur est donnée avec sa marge d'erreur ; et le FWI suit les feux réels (corrélation de rang de 0,87 avec les feux de végétation des SIS sur 13 ans, et de 0,84 avec le niveau officiel en 2026, comparaison des années, #112)
- **Easy :** oui, une fois `feux.csv` et la table commune → maille prêts : un comptage par jour
- **Robust :** oui sur plusieurs saisons. Jugé sur 9 saisons avec la règle de Q4 (validation glissante, 614 départs) : 15,8 %, marge de 11,1 % à 20,8 %. La conclusion tient dans 8 variantes de calcul (pondération du FWI, sans les Vosges, sans 2020 ni 2022, saison seule, budget de 10 ou 30 jours, 67 seul) : la règle bat le hasard, borne basse comprise ([marges des KPI](../docs/analyse/marges-kpi.md), partie 5). Une saison seule ne se lit pas (de 0 à 43 départs couverts). Avec le seuil calé sur 2017-2022 : 2023 a 14 jours de renfort et 15 départs couverts sur 55, 2024 n'a **aucun** jour de renfort (0 sur 10), 2025 a 5 jours et 8 départs couverts sur 58

### Garde-fous

- **Garde-fou 1, les jours de renfort utilisés :** jamais plus que le FWI seul sur le même test, soit 19 jours sur 2023-2025. Un taux qui monte parce que la règle a déclenché plus de jours ne compte pas
- **Garde-fou 2, la précision :** part des jours de renfort avec au moins un départ dans la zone. Valeur de départ : 74 % (14 jours sur 19), Grand Est, test 2023-2025, FWI seul. Elle ne doit pas baisser. Elle montre aussi les fausses alertes : 5 jours sur 19 sans aucun départ
- **Garde-fou 3, la surface brûlée des départs couverts :** part de la surface brûlée de la période qui vient des départs couverts, avec leur surface moyenne à côté de celle des autres départs. Valeur de départ : 24 % (59,2 ha sur 243,3), soit 2,6 ha en moyenne pour un départ couvert contre 1,8 ha pour les autres, Grand Est, test 2023-2025, FWI seul. Sur le passé, personne n'a renforcé ces jours-là : c'est la référence sans renfort. En suivi, si le renfort sert à quelque chose, les départs couverts doivent brûler moins que les autres. Si le taux monte sans que leur surface baisse, couvrir n'a pas protégé
- **Avec eux :**
  - **volume :** le nombre de départs de la période, toujours affiché à côté du taux
  - **seuil plancher :** en dessous de 20 départs, on ne lit pas le taux d'une saison seule, on cumule les saisons. Le 67 seul n'atteint jamais ce plancher sur le test
  - **règle fixée à l'avance :** les années de calage et de test, la saison, la définition d'un départ et le budget sont dans le journal (19/11) avant de calculer

### Détournement (K4)

- **Par qui :** nous, en présentant H3 au SDIS, sans mauvaise foi : on a envie que la règle combinée gagne
- **Comment :**
  - laisser la règle combinée déclencher plus de jours que le FWI seul (avec 13 jours par saison au lieu de 6, le FWI seul passe déjà de 19 % à 33 %)
  - ou recaler les années de calage après avoir vu le test
  - ou ne compter que la saison mars-octobre pour gagner un point (20 % au lieu de 19 %)
- **Effet :** on annonce que H3 est validée alors que la règle choisit les jours aussi mal ou plus mal. Le SDIS paie une règle plus compliquée pour rien
- **Garde-fou :** les jours utilisés (19 au plus), la précision (74 % au moins), les années et la période écrites dans le journal avant le calcul. Il a servi : au test, la règle combinée couvrait 66 départs, mais avec 105 jours (#99)
- **Risque résiduel :**
  - un seuil fixe ne tient pas le budget d'une saison à l'autre : sur les années de calage, il aurait donné entre 0 jour (2021) et 40 jours (2020). Le plafond de jours dans la règle reste à tester
  - la météo observée fait mieux que la prévision de la veille : on surestime ce que ferait une règle réelle
  - les départs hors saison (novembre à février) ne seront jamais couverts, quelle que soit la règle

### Pre-mortem

On est fin 2027, le SDIS a mal réglé son dispositif renforcé à cause de cet indicateur. Pourquoi ?

| # | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Une saison chaude : la règle déclenche bien plus de jours que prévu, le budget explose en août, et le taux monte sans que la règle soit meilleure | forte (le seuil calé sur 2006-2016 a donné 44 jours par saison au lieu de 20 sur 2017-2025) | forte | jours utilisés affichés à côté du taux, et un plafond de jours par saison dans la règle |
| 2 | On a lu le taux sur le 67 seul, ou sur une saison seule, et une saison à 1 feu (2024) l'a rendu absurde | forte | moyenne | lecture sur le Grand Est et sur plusieurs saisons, seuil plancher de 20 départs |
| 3 | La prévision de FWI de la veille est moins bonne que l'observé : la règle couvre moins que prévu | moyenne | moyenne | refaire le test avec des prévisions si on en trouve, et comparer en fin de saison 2027 les jours déclenchés aux jours où le FWI observé dépassait le seuil |

### Rôle de chaque indicateur

| Indicateur | Rôle | Pourquoi |
|---|---|---|
| Taux de départs couverts, avec les jours de renfort utilisés | KPI principal | répond à la décision « à partir de quand renforcer », pour un budget de jours donné |
| Taux de feux de 1 ha ou plus couverts | KPI secondaire | 10 % des feux font 85 % de la surface brûlée : ce sont eux qui coûtent. Valeur de départ : 6 sur 25 (FWI seul, Grand Est, test 2023-2025) |
| Jours de renfort utilisés par saison | garde-fou | mesure le coût. Monte si la règle déclenche trop |
| Précision (jours de renfort avec au moins un départ) | garde-fou | baisse si on ajoute des jours peu risqués. Dit aussi le nombre de fausses alertes |
| Surface brûlée des départs couverts (part et surface moyenne) | garde-fou | un départ couvert n'est pas un départ éteint plus tôt : dit si le renfort limite vraiment les dégâts |
| Part des jours avec feu par niveau de danger (FWI en 4 niveaux) | complémentaire | traduit le seuil dans les 4 niveaux que le SDIS connaît. Ne guide pas seul le déclenchement : il ne tient pas compte du budget de jours |
| Nombre de départs de la période, années non renseignées, part des départs hors juin-septembre (43 %) | contexte | dit si le taux est lisible, ne guide pas l'action |
| Les 20 jours de FWI le plus haut choisis après coup ; les jours « modéré » ou plus de la Météo des forêts ; le taux du 67 seul | écartés | raisons dans les [écartés du jeu](#écartés) |

### Référence, bruit et seuil d'alerte (Q3, Q4, séance 3)

La méthode, commune à tout le jeu, est dans le [journal](decisions.md) (08/12). Pour ce KPI :

- **Référence :** la dernière saison lisible (au moins 20 départs), sur l'année entière comme le KPI. On compare toujours une saison entière à une autre, donc la saisonnalité à l'intérieur de l'année ne joue pas
- **[a %] mesuré** sur la couche nettoyée, avec la règle de Q4 (`python -m src.bruit`, détail dans [`series.csv`](../docs/analyse/bruit/series.csv)) :

| Saison | Départs couverts | Jours de renfort | Taux | Lisible |
|---|---|---|---|---|
| 2020 | 22 sur 175 | 20 | 12,6 % | oui |
| 2021 | 0 sur 70 | 0 | 0 % | oui |
| 2022 | 43 sur 174 | 20 | 24,7 % | oui |
| 2023 | 17 sur 55 | 20 | 30,9 % | oui |
| 2024 | 0 sur 10 | 0 | 0 % | non (10 départs) |
| 2025 | 11 sur 58 | 11 | 19,0 % | oui |
| 2017-2025 cumulé | 97 sur 614 | 131 | **15,8 %** (marge 11,1 % à 20,8 %) | |

- **Historique retenu :** 2020-2025, à cause de la saisie de la BDIFF avant 2020 (raison dans le [journal](decisions.md), 08/12)
- **Tendance :** aucune qui se mesure (corrélation de rang de 0,60 avec l'année sur les 5 saisons lisibles, valeur p de 0,28)
- **Bruit :** la plus forte variation d'une saison lisible à la suivante est de **24,7 points** (0 % en 2021, 24,7 % en 2022). La variation médiane est de 12,6 points. Ce qui fait le bruit, c'est d'abord l'été : en 2021 et en 2024, le FWI n'a jamais dépassé le seuil recalé, donc 0 jour de renfort et 0 % quelle que soit la qualité de la règle
- **Seuil d'alerte :** une saison qui s'écarte de **plus de 25 points** de la dernière saison lisible. La dernière lecture est dans le bruit : 19,0 % en 2025 contre 30,9 % en 2023, soit 11,9 points de moins
- **Décision liée :** dans le bruit, on recale le seuil avant la saison suivante comme prévu, sans rien changer. Au-delà, avant de recaler, on cherche l'explication avec le plan d'attribution : la saisie (départements renseignés, nombre de départs), l'été (jours au-dessus du seuil) ou la règle. Si c'est une baisse alors que la saison a eu ses 20 jours de renfort, la règle ne choisit plus les bons jours : on la reteste contre le FWI seul à seuil fixe avant la saison suivante
- **L'écart visé dépasse-t-il le bruit ? Non.**
  - l'objectif 1 visait +4 points (19 % → 23 %), moins que la variation médiane d'une saison à l'autre. C'est une autre façon de dire ce qu'avait montré la marge (point 6 de l'objectif)
  - l'objectif v1 (au moins 11 % sur 2026) tolère 4,8 points sous 15,8 % : lui aussi est dans le bruit d'une saison. Une saison seule ne confirme ni ne réfute la règle. 2026 se lira donc deux fois : seule contre l'objectif v1, et cumulée avec 2017-2025, avec sa marge
  - un point joue pour 2026 : elle a déjà eu ses 20 jours de renfort (du 29/04 au 08/07, seuil recalé à 20,4). Un échec ne pourra pas venir d'un été sans aucun jour de renfort, comme 2021
- **Garde-fous du KPI** (jours de renfort, précision, nombre de départs) : leur ligne est dans le [tableau du jeu](#référence-bruit-et-seuil-dalerte-de-chaque-indicateur-séance-3)

### Ce que ça donne pour le seuil

- Dans le 67, le FWI moyen vaut environ 27 les jours « modéré » de la Météo des forêts et 43 les jours « élevé » (médianes, de juin 2024 à août 2026 : 44 et 6 jours)
- Un seuil calé pour 20 jours tombe vers FWI 23, donc en dessous du niveau « modéré »
- La règle proposée au SDIS aura deux parties : un seuil de FWI seul (la règle combinée de H3 ne fait pas mieux, #99), et un plafond de jours par saison (ou un seuil revu chaque année sur les dernières saisons)

### Indicateur complémentaire : part des jours avec feu, par niveau de danger

La Météo des forêts a 4 niveaux, mais elle ne suffit pas pour les lire : elle ne couvre que juin à septembre depuis 2024, et n'a jamais été « très élevé » dans le Grand Est en 2024-2025 (la première fois, c'est le 30/07/2026, et la BDIFF 2026 n'existe pas encore). On classe donc chaque jour en 4 niveaux d'après son FWI, qui existe tous les jours depuis 2006.

| | |
|---|---|
| Niveau du jour | d'après le FWI moyen du département ce jour-là (pondéré par la forêt de ses communes, #91) : **faible** sous 11,2 ; **modéré** de 11,2 à 23,0 ; **élevé** de 23,0 à 38 ; **très élevé** à partir de 38 |
| Numérateur | nb de jours × départements du niveau avec au moins un feu saisi dans la BDIFF |
| Dénominateur | nb de jours × départements du niveau |
| Unité | %, toujours affiché avec le nombre de jours du niveau |
| À côté | la part des feux partis à ce niveau, pour ne pas oublier que la plupart partent les jours faibles ou modérés |
| Période | toute l'année, années renseignées seulement (règle P1) : 2006-2025, 31 413 jours × départements, 735 feux |
| Périmètre | Grand Est, le 67 pour information |
| Fréquence | une fois par saison, à la fin de la saison, comme le KPI principal |
| Propriétaire | le même que le KPI principal (supposé, #41) |
| Où le voir | page « 4. Détails » du tableau de bord (table `JoursFWI`) |

Pourquoi ces seuils (décidés le 09/12, #147) :
- **23,0** sépare modéré et élevé : c'est le seuil du KPI principal, calé pour 20 jours de renfort par saison. Le niveau « élevé » veut donc dire « un jour où la règle aurait renforcé »
- **11,2** reprend une limite des classes européennes d'EFFIS, et **38** laisse au niveau « très élevé » environ 1 jour sur 240, assez pour qu'il se lise
- on a écarté deux autres jeux de seuils. Les classes d'EFFIS (5,2 / 11,2 / 21,3) sont trop basses pour le Grand Est : le niveau « faible » ne garde qu'un feu sur quatre, et l'accord avec le bulletin n'est que de 58 %. Des seuils calés sur le bulletin (22 / 41,5 / 59,5) collent à 96 % aux niveaux publiés, mais le niveau « très élevé » ne tombe qu'un jour en 19 ans
- avec 11,2 / 23,0 / 38, le niveau du FWI est le même que celui du bulletin 79 % des jours publiés de 2024-2025

Valeurs de départ (Grand Est, 2006-2025) :

| Niveau | FWI | Jours | Jours avec feu | Part des jours avec feu | Part des feux |
|---|---|---|---|---|---|
| faible | < 11,2 | 27 220 | 303 | 1,1 % | 46,4 % |
| modéré | 11,2 à 23 | 3 027 | 196 | 6,5 % | 30,2 % |
| élevé | 23 à 38 | 1 035 | 100 | 9,7 % | 16,6 % |
| très élevé | ≥ 38 | 131 | 35 | 26,7 % | 6,8 % |

- **Lecture :** un jour « très élevé » sur quatre a eu un feu, contre un sur cent au niveau « faible ». Mais 77 % des feux partent les jours faibles ou modérés : le niveau dit quand le risque est le plus fort, pas où sont la plupart des feux
- **Robuste :** l'ordre des niveaux tient sur 2017-2025 (1,3 %, 7,0 %, 10,6 %, 28,9 %) et dans le 67 seul (1,2 %, 10 %, 20 %, 30 %, sur 10 jours « très élevé » seulement). Avant 2017, il y a trop peu de jours saisis pour séparer les niveaux du haut : 10 jours « très élevé », aucun feu
- **Limites :**
  - les jours « très élevé » sont rares et groupés : 67 des 131 tombent en 2022, et presque tous en juillet et août. Une saison seule ne se lit pas
  - ce n'est pas le niveau officiel : le bulletin ajoute la sécheresse de la végétation et l'avis des prévisionnistes. On le présente comme « le niveau d'après le FWI », jamais comme celui de Météo-France
  - un jour = un département : un jour dangereux dans les Vosges compte à part d'un jour calme dans la Marne
- **Calcul :** dans Power BI (requête `15_JoursFWI.pq`), et en Python sur `jour_departement.csv` (colonnes `fwi_moyen`, `nb_feux`, `statut_bdiff`)

Lien avec le KPI de Firas : lui dit **où** renforcer, celui-ci **quand**. Les deux se lisent ensemble.

Chiffres recalculés le 25/11/2026 avec le FWI du pipeline, pondéré par la forêt (#91), sur `feux_travail.csv` (735 feux sans le doublon de Haguenau, 123 sur le test 2023-2025). On retrouve ceux de la relecture de Firas sur #94. Les chiffres du 20/11 (toutes les mailles du rectangle) restent dans l'historique git.

## Franck : un seuil commun ou un seuil propre au 67 (Q5)

### Objectif (rappel)

- **Question (Q5) :** l'indice se comporte-t-il dans le Bas-Rhin comme dans le reste du Grand Est ? Hypothèse H5 : le bon seuil n'est pas le même d'un département à l'autre
- **Décision du SDIS :** garder le seuil régional pour lancer le dispositif renforcé, ou prendre un seuil propre au Bas-Rhin
- **Objectif :** dire au SDIS 67 si un seuil propre couvre nettement plus de départs que le seuil régional, pour le même nombre de jours de renfort
- **Les trois formulations, l'objectif SMART et la situation de référence :** dans [diagnostic et objectifs](01_diagnostic_objectifs.md), partie 2, Franck. En bref : le seuil propre est recommandé s'il couvre au moins 20 % de départs en plus que le seuil régional sur 2017-2025, sans plus de jours de renfort. Valeur de départ **−10 %** (35 départs couverts sur 63 contre 39) : on garde le seuil régional. Détail plus bas, dans « Valeur de départ »
  - **marge d'erreur de la valeur de départ : de −21 % à −2 %** (à 95 %, en tirant 10 000 fois des jours entiers, car les départs d'un même jour ne sont pas indépendants ; `python -m src.marges`, [marges des KPI](../docs/analyse/marges-kpi.md), #114). Aucun tirage n'atteint +20 % : garder le seuil régional ne tient pas au hasard des départs du test

**Pourquoi pas les années de Lawson (calage 2017-2022, test 2023-2025).** Le journal du 19/11 donne deux jeux d'années : FWI seul, calage 2006-2016 et test 2017-2025 ; règle de H3, calage 2017-2022 et test 2023-2025, parce qu'elle a besoin des vacances scolaires. Mes deux seuils sont du FWI seul, donc je prends le premier. Et sur 2023-2025 le 67 n'a que 13 départs (2, 1 et 10) : sous le plancher de 20, je ne pourrais rien recommander. Pour qu'on puisse lire mon KPI à côté de celui de Lawson, je donne aussi l'écart sur ses années, pour information : 2 départs couverts sur 13 avec les deux seuils.

### Indicateur principal : écart de départs couverts entre le seuil propre et le seuil régional

| | |
|---|---|
| Formule | (départs du 67 couverts par le seuil propre − départs du 67 couverts par le seuil régional) ÷ départs du 67 couverts par le seuil régional |
| Départ couvert | un départ de feu du 67 survenu un jour de renfort de la règle. Même définition que le KPI de Lawson |
| Jour de renfort, seuil régional | un jour où le FWI moyen du Grand Est dépasse la valeur dépassée en moyenne 20 jours par saison (mars à octobre) sur 2006-2016. C'est la règle de Lawson, avec le FWI moyen pondéré par la forêt (journal du 22/11) : 14,1 au lieu de 13,5 |
| Jour de renfort, seuil propre | un jour où le FWI moyen du 67 dépasse la valeur dépassée en moyenne 20 jours par saison sur 2006-2016, calculée sur le 67 seul |
| Unité | %, toujours affiché avec les deux taux de départs couverts et les jours de renfort utilisés par chaque règle dans le 67 |
| Paramètres | le budget (20 jours par saison, supposé, à remplacer par le chiffre du SDIS, #41) ; les années de calage et de test (2006-2016 et 2017-2025, journal du 19/11) ; la zone du 67 (les mailles de ses communes, #62, avec le FWI moyen pondéré par la forêt) ; ce qu'on appelle un départ (tous les feux de la BDIFF, ou ceux de 1 ha ou plus) |
| Seuil de décision | + 20 % ou plus, sans plus de jours de renfort : seuil propre. En dessous : seuil régional. Fixé ici, avant le calcul |
| Période | l'année entière, comme le KPI de Lawson. Les départs de novembre à février comptent au dénominateur |
| Périmètre | Bas-Rhin, comparé au Grand Est |
| Granularité | un jour × une zone |
| Fréquence | une fois, avant la saison 2027. À refaire si le SDIS donne son budget (#41) ou si la zone change (#62) |
| Propriétaire | au SDIS 67, le service qui déclenche le dispositif renforcé, comme pour le KPI de Lawson (supposé, à confirmer, #41). Il refait la comparaison avant la saison 2027, puis si le budget de jours ou la zone change |

Pourquoi un écart et pas deux taux séparés : la décision ne porte pas sur le niveau du taux (c'est le KPI de Lawson) mais sur la différence entre deux règles. Un écart de 0 veut dire « le seuil régional suffit ».

### Valeur de départ (calculée le 22/11)

Test 2017-2025, départs du 67 sur les années renseignées (63), sans le doublon de Haguenau. Pour chaque règle : le seuil, les départs couverts et les jours de renfort par saison.

| Calcul | Seuil régional | Seuil propre au 67 | Écart | Sans 2020 et 2022 (13 départs) |
|---|---|---|---|---|
| FWI moyen pondéré par la forêt (celui du journal, retenu) | 14,1 : 39 sur 63, 44 jours | 13,2 : 35 sur 63, 39 jours | **−10 %** | 6 contre 5 |
| Moyenne simple des communes (contrôle) | 14,8 : 36 sur 63, 44 jours | 13,9 : 34 sur 63, 39 jours | −6 % | 5 contre 5 |
| Méthode de Lawson (toutes les mailles, rectangle du 67) | 13,5 : 37 sur 63, 45 jours | 13,4 : 37 sur 63, 41 jours | 0 % | 6 contre 5 |
| Années de Lawson (calage 2017-2022, test 2023-2025), pour info | 23,0 : 2 sur 13, 6 jours | 20,9 : 2 sur 13, 9 jours | 0 % | - |

- **Lecture :** dans aucun calcul le seuil propre ne couvre plus de départs. Il est un peu plus bas que le seuil régional, mais le FWI du 67 est aussi plus bas que celui de la région : il déclenche un peu moins de jours (39 contre 44) et couvre un peu moins de départs. Rapportées aux jours utilisés, les deux règles font pareil, environ 3,4 fois mieux que le hasard
- **Décision, avec la règle fixée avant le calcul :** on est loin des +20 %. On garde le seuil régional pour le 67
- **Garde-fous :** le seuil propre n'utilise pas plus de jours (garde-fou 1 tenu). Sans 2020 et 2022, il ne reste que 13 départs, sous le plancher, et l'écart reste négatif ou nul : ça ne change pas la décision
- **Le problème vu par Lawson reste :** calé pour 20 jours sur 2006-2016, chaque seuil en donne 40 à 45 sur 2017-2025. Ça touche les deux règles de la même façon, ce n'est donc pas un argument pour le seuil propre
- **À refaire** avec le pipeline quand le FWI moyen sera dans `jour_departement.csv` (étape 5), et si le SDIS donne son budget de jours (#41). Les chiffres d'ici viennent d'un calcul à part, avec la même méthode
- **Retrouver les seuils de Lawson** (13,5 et 13,4, 45 et 41 jours) avec sa méthode montre que mon calcul suit bien le sien

### Changer un paramètre : le niveau officiel « modéré » → « élevé »

Avant d'avoir le FWI sur toutes les années, la Météo des forêts montre déjà l'effet d'un seuil commun. Niveau officiel du lendemain, 2024-2025, jours de juin à septembre :

| | 67, seuil « modéré » | Reste du Grand Est, seuil « modéré » | 67, seuil « élevé » | Reste du Grand Est, seuil « élevé » |
|---|---|---|---|---|
| Jours au-dessus du seuil, par département | 5 | 7,1 en moyenne | 0 | 0,2 en moyenne |
| Départs couverts | 3 sur 8 | 6 sur 38 | 0 sur 8 | 1 sur 38 |

- **Ce qui change :** à « élevé », le 67 ne déclenche plus jamais, alors que d'autres départements déclenchent encore quelques jours. Un même seuil officiel ne donne ni les mêmes jours ni les mêmes départs couverts selon le département
- **Ce qui ne se lit pas :** 8 départs dans le 67, sous le plancher de 20. Ces chiffres montrent l'effet d'un seuil commun, ils ne prouvent rien sur le bon seuil
- **Décision :** on ne compare pas sur la Météo des forêts (3 étés, juin à septembre). On compare sur le FWI, 2017-2025, année entière

### Source et faisabilité

- **Sources :**
  - BDIFF, export Grand Est 2006-2025, nettoyé dans `data/processed/feux.csv` (#66). Voir la [fiche BDIFF](../docs/sources/fiche-bdiff.md)
  - FWI de Copernicus, 2006-2025, grille d'origine 0,25° (13 × 22 mailles). Voir la [fiche Copernicus](../docs/sources/fiche-copernicus-indices-danger.md)
  - Météo des forêts 2024-2026, seulement pour la première lecture ci-dessus (`data/processed/meteo_des_forets.csv`)
  - la table commune → maille (#62) pour la zone du 67
- **Champs :**
  - BDIFF : `Date de première alerte`, `Département`, `Code INSEE`
  - Copernicus : `fwinx`, `valid_time`, `latitude`, `longitude`
  - Météo des forêts : `date` (+1 jour), `num_dep`, `niveau_j1`
- **Lignes utilisables :**
  - 735 feux sur 736 (doublon de Haguenau retiré, règle B3), dont 83 dans le 67
  - test 2017-2025 dans le 67 : 63 départs (22 en 2020, 28 en 2022, 2 en 2023, 1 en 2024, 10 en 2025). 2017, 2018, 2019 et 2021 sont « non renseigné » (règle P1) et sortent du dénominateur, jamais comptées à 0
  - le calage n'utilise que le FWI, complet tous les jours : les années vides de la BDIFF ne le gênent pas
- **Ce qui manquait :** le FWI de 2006-2015 et 2023-2025, envoyé par Lawson le 22/11 (même grille 13 × 22, années complètes, et identique au mien pour 2023-2025), et la table #62 pour la zone du 67, faite dans #89
- **Calcul :** quelques lignes de `pandas` et `xarray`, le même que celui de Lawson, lancé deux fois (zone Grand Est, zone 67)

### Proxy et biais

| Terme voulu | Proxy | Biais | Sens |
|---|---|---|---|
| tous les départs du 67 | les feux saisis dans la BDIFF | 4 années vides sur les 9 du test, et 50 des 63 départs en 2020 et 2022 | flou. Le résultat dépend surtout de deux étés |
| l'indice sur lequel le SDIS décide | le FWI de Copernicus | ce n'est pas l'indice officiel, et il est calculé avec la météo observée, pas la prévision de la veille | **surestime** ce que ferait une règle réelle, pour les deux seuils de la même façon |
| le danger dans le Bas-Rhin | le FWI moyen des mailles du 67 | une maille déborde sur l'Allemagne, la Moselle ou les Vosges ; les Vosges du Nord et la plaine d'Alsace n'ont pas le même climat | **sous-estime** l'écart entre secteurs du 67 |
| le danger régional | le FWI moyen du Grand Est | la moyenne de 10 départements écrase les extrêmes | **surestime** l'avantage d'un seuil propre |

### RACER

- **Relevant :** il répond directement à la décision « seuil commun ou seuil propre », sans redire ce que mesure le KPI de Lawson
- **Accepted :** « un seuil propre au 67 couvre X % de départs en plus pour le même nombre de jours » se dit en une phrase. Le seuil actuel du SDIS est à confirmer (#41)
- **Credible :** moyen. Les années de calage et de test, le budget et le seuil de décision sont écrits avant le calcul, et la valeur est donnée avec sa marge d'erreur, mais le test du 67 repose sur deux étés
- **Easy :** oui, une fois le FWI 2006-2025 et la table #62 prêts : le calcul de Lawson, lancé sur deux zones
- **Robust :** chiffré : −10 %, entre −21 % et −2 % (#114). La marge reste négative, donc même en tenant compte du hasard le seuil propre ne fait pas mieux, et aucun des 10 000 tirages n'atteint +20 %. Deux limites : la marge ne compte que le hasard des départs du test, les deux seuils calés sur 2006-2016 sont pris tels quels ; et 50 des 63 départs sont en 2020 et 2022, d'où le garde-fou 2 et l'affichage année par année

### Garde-fous

- **Garde-fou 1, les jours de renfort utilisés dans le 67 :** le seuil propre n'en utilise jamais plus que le seuil régional sur le même test. Un écart qui vient de jours en plus ne compte pas
- **Garde-fou 2, le résultat sans 2020 et 2022 :** l'écart est recalculé sans ces deux étés. S'il change de signe, on ne recommande pas de seuil propre
- **Avec eux :**
  - **volume :** le nombre de départs couverts par chaque règle, toujours affiché à côté de l'écart
  - **seuil plancher :** 20 départs au moins sur la période de test, sinon pas de recommandation (63 sur 2017-2025 : il passe)
  - **règle fixée à l'avance :** années, budget, zone et seuil de décision sont dans cette fiche avant le calcul

### Détournement (K4)

- **Par qui :** nous, sans mauvaise foi, si on a envie de montrer que le 67 « mérite » son propre seuil et plus de moyens (c'est l'un des enjeux de la commande)
- **Comment :**
  - caler le seuil propre pour un peu plus de 20 jours (un seuil plus bas couvre forcément plus)
  - choisir la zone du 67 après avoir vu le résultat (seulement les mailles boisées)
  - ne garder que les années où le seuil propre gagne
- **Effet :** on annonce un gain qui vient du nombre de jours ou du choix de la zone. Le SDIS complique son dispositif pour rien, et demande des moyens sur un argument faux
- **Garde-fou :** les jours utilisés (pas plus que le seuil régional), la zone fixée par #62, les années du journal du 19/11, le résultat sans 2020 et 2022
- **Risque résiduel :**
  - le FWI n'est pas l'indice officiel : un seuil propre en FWI est à traduire en niveaux de la Météo des forêts, avec le même chevauchement que dans la fiche Copernicus
  - le climat change : un seuil fixe calé sur des années anciennes peut déclencher beaucoup plus de jours sur les années récentes (calé pour 20 jours sur 2006-2016, le seuil régional en donne 44 par saison sur 2017-2025 avec le FWI du pipeline, voir « Valeur de départ »)

### Pre-mortem

On est fin 2027, le SDIS a pris le mauvais seuil à cause de cet indicateur. Pourquoi ?

| # | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | L'écart venait de 2020 et 2022 seulement. En 2027, le seuil propre ne fait pas mieux que le régional | forte | moyenne | le résultat sans 2020 et 2022, et l'affichage année par année |
| 2 | Le seuil propre a été calé sur plus de jours que le régional, sans qu'on le voie : il « gagne » parce qu'il déclenche plus | moyenne | forte | les jours utilisés comptés pour chaque règle, jamais plus pour le seuil propre |
| 3 | Le 67 prend son seuil, les autres départements aussi : le budget régional de jours n'est plus tenu | moyenne | moyenne | le nombre total de jours du Grand Est affiché à côté, et la décision prise avec la région, pas par le 67 seul |

### Rôle de chaque indicateur

| Indicateur | Rôle | Pourquoi |
|---|---|---|
| Écart de départs couverts entre le seuil propre et le seuil régional, à jours égaux | KPI principal | répond à la décision « seuil commun ou propre » |
| Jours de renfort utilisés dans le 67 par chaque règle | garde-fou | un écart qui vient de jours en plus ne compte pas |
| Écart recalculé sans 2020 et 2022 | garde-fou | dit si deux étés font tout le résultat |
| Jours au niveau « modéré » ou plus par département, Météo des forêts 2024-2026 (67 : 60, Vosges : 50, Marne : 110) | contexte | montre qu'un même seuil ne donne pas les mêmes jours partout. Ne tranche pas |
| Feux de végétation des SIS par département (67 : 214 sur 1 824 dans le Grand Est en 2024) | contexte | dit le poids du 67 dans la région, avec une source qui n'a pas les années vides de la BDIFF |
| Feux par an pour 10 000 ha de forêt, sur les années renseignées de chaque département (67 : 0,54, 3e sur 10, après les Vosges 0,80 et les Ardennes 0,66 ; Haut-Rhin 0,31, les autres entre 0,06 et 0,22) | contexte | la Q5 parle de « surface forestière comparable » : à forêt égale, le 67 a plus de feux que la plupart des départements. Limite : la saisie BDIFF reste inégale (8 années renseignées dans le 67, 15 dans les Vosges) |
| Taux de départs couverts du 67 au niveau « modéré », Météo des forêts 2024-2025 (3 sur 8) | écarté | 8 départs : il se joue à un feu. Donné pour information |
| Classement des départements par nombre de feux BDIFF | écarté | il mesure surtout la saisie (les Vosges font la moitié des feux de la région). Personne ne changerait de seuil à cause de lui |

Lien avec les autres fiches : Lawson dit **à partir de quand** renforcer dans le Grand Est, celle-ci dit si ce **quand** vaut aussi pour le 67.

Chiffres recalculés le 22/11/2026 sur `feux.csv` (735 feux, sans le doublon de Haguenau), `meteo_des_forets.csv`, `foret_commune.csv` (BD Forêt, 10 départements), `interventions_sis.csv` tel quel depuis #87 (1 824 feux de végétation dans le Grand Est en 2024, Ardennes comprises), et le FWI 2006-2025 avec `commune_maille.csv` (#89).

### Référence, bruit et seuil d'alerte de l'écart (Q5)

La méthode, commune à tout le jeu, est dans le [journal](decisions.md) (08/12). Une saison est lisible pour ce KPI si le seuil régional y couvre au moins 20 départs du 67 : c'est le dénominateur de l'écart.

Saison par saison, Bas-Rhin, année entière, les deux seuils calés sur 2006-2016 (`python -m src.bruit`, lignes `ecart67`, `jours67_region` et `jours67_propre` de [`series.csv`](../docs/analyse/bruit/series.csv)) :

| Saison | Départs du 67 | Seuil régional : couverts (jours) | Seuil propre : couverts (jours) | Écart | Lisible |
|---|---|---|---|---|---|
| 2017 à 2019 | non renseigné | (22, 75, 64) | (20, 79, 46) | | non |
| 2020 | 22 | 13 (90) | 12 (70) | −1 départ | non (13 couverts) |
| 2021 | non renseigné | (4) | (2) | | non |
| 2022 | 28 | 20 (53) | 18 (48) | −2 départs (−10 %) | oui |
| 2023 | 2 | 0 (53) | 0 (51) | 0 | non |
| 2024 | 1 | 0 (3) | 0 (8) | 0 | non |
| 2025 | 10 | 6 (32) | 5 (31) | −1 départ | non (6 couverts) |
| 2017-2025 cumulé | 63 | 39 (396, soit 44 par saison) | 35 (355, soit 39 par saison) | **−10 %**, marge −21 % à −2 % | |

- **Référence :** le cumul 2017-2025, −10 % (35 contre 39). Une saison seule ne sert pas de référence : seule 2022 est lisible
- **Historique retenu :** les années renseignées du 67 dans 2017-2025, c'est-à-dire 2020 et 2022 à 2025. Elles sont toutes dans l'historique 2020-2025 du jeu, donc le cumul ne mélange pas deux périodes de saisie
- **Bruit : non estimable.** La méthode du jeu demande au moins 3 variations entre saisons lisibles qui se suivent, et on n'en a aucune. La seule mesure du hasard est la marge d'erreur (−21 % à −2 %)
- **Seuil d'alerte du KPI :** pas de seuil sur l'écart lui-même. On le relit sur le cumul quand une nouvelle saison de la BDIFF est publiée. La règle de décision ne change pas : seuil propre seulement à +20 % ou plus
- **L'écart visé dépasse-t-il le bruit ?** Le bruit ne se mesure pas, mais la marge suffit pour décider : il faudrait passer de −10 % à +20 %, et aucun des 10 000 tirages n'atteint +20 %. Le garde-fou « sans 2020 et 2022 » ne se lit pas non plus : il ne reste que 13 départs, et 6 couverts contre 5

**Le garde-fou, les jours de renfort de chaque seuil.** C'est le garde-fou 1 : le seuil propre ne doit pas utiliser plus de jours que le seuil régional. Les jours ne dépendent que du FWI, qui n'a pas de trou de saisie : on les lit sur toutes les saisons 2017-2025.

- **Ce qu'on lit :** l'écart de jours, seuil propre moins seuil régional, saison par saison : −2, +4, −18, −20, −2, −5, −2, +5 et −1 de 2017 à 2025, soit −41 jours en cumul. Les jours de chaque seuil varient beaucoup plus (86 et 68 jours de 2020 à 2021), mais c'est l'été, qui touche les deux seuils pareil
- **Seuil d'alerte :** une saison où le seuil propre déclenche plus de 5 jours de plus que le seuil régional (la plus forte valeur vue, en 2024), ou un cumul où il en déclenche plus
- **Décision liée :** on refait la comparaison des deux seuils à jours égaux avant la saison suivante. Sinon le seuil propre pourrait « gagner » des départs parce qu'il déclenche plus de jours (risque 2 du pre-mortem)
- **Dernière lecture :** 2025, −1 jour (31 contre 32), cumul −41 : pas d'alerte

## Jeu d'indicateurs v0 (groupe)

Mise en commun des 4 fiches de ce fichier : Firas (**où** renforcer, Q1), Lawson (**quand** renforcer, Q3 et Q4), Franck (**avec quel seuil dans le 67**, Q5), Denis (**contre quoi** faire de la prévention, Q2). Version 0, reprise en FOAD pour faire la v1.

### Les décisions du SDIS et le chiffre qui y répond

| Décision du SDIS 67 (commande) | Chiffre qui la guide | Fiche |
|---|---|---|
| à partir de quand lancer le dispositif renforcé | taux de départs couverts à budget fixé | Lawson |
| où placer des moyens fixes (guet, patrouilles) | part des départs dans les communes régulières | Firas |
| garder le seuil régional ou prendre un seuil propre au 67 | écart de départs couverts entre le seuil propre et le seuil régional, à jours égaux | Franck |
| sur quel levier mettre la prévention | part des départs de cause involontaire parmi les causes connues | Denis |

### Le jeu

| Rôle | Indicateur | Valeur de départ | Période | Pourquoi ce rôle |
|---|---|---|---|---|
| **KPI principal** | Taux de départs couverts à budget fixé, avec les jours de renfort utilisés | 19 % (23 sur 123, 19 jours de renfort ; marge 9,5 % à 28,8 %) ; sur 9 saisons avec la règle de Q4, 15,8 % (97 sur 614, 131 jours ; marge 11,1 % à 20,8 %), Grand Est, test 2023-2025, FWI du pipeline. Se lit sur le Grand Est : le 67 seul (13 départs sur le test) est donné pour information | année entière | répond à la question centrale de la commande : le seuil de déclenchement. C'est aussi lui qui a testé H3 : non validée (#99) |
| KPI secondaire | Part des départs dans les communes régulières (classées avant la saison) | 27 % (3 sur 11), 67, 2024-2025, pour 4,6 % de la surface | saison mars-octobre | prépare le principal : une fois le jour décidé, où envoyer les moyens |
| KPI secondaire | Écart de départs couverts entre le seuil propre au 67 et le seuil régional, à jours égaux, toujours affiché avec l'écart sans 2020 et 2022 | −10 % (35 contre 39 départs sur 63, 39 et 44 jours par saison), 67, test 2017-2025 | année entière | dit si le seuil du principal vaut aussi pour le 67. Se lit avec lui : même définition d'un départ couvert, même budget |
| KPI secondaire | Part des départs de cause involontaire parmi les causes connues | 60 % (58 sur 97), Grand Est 2006-2025 | année entière | dit sur quel levier mettre la prévention, toute l'année |
| KPI secondaire | Feux de 1 ha ou plus couverts (jours de renfort) | 6 sur 25, Grand Est, test 2023-2025 | année entière | 10 % des feux font 85 % de la surface brûlée : ce sont eux qui coûtent |
| Garde-fou | Jours de renfort utilisés par saison, et pour chaque règle dans le 67 | 19 jours sur 2023-2025 (6 par saison) ; dans le 67, 44 jours par saison pour le seuil régional et 40 pour le seuil propre (test 2017-2025) | année entière | mesure le coût du principal. Monte si la règle déclenche trop |
| Garde-fou | Précision : jours de renfort avec au moins un départ | 74 % (14 jours sur 19) | année entière | baisse si on ajoute des jours peu risqués. Donne aussi les fausses alertes (5 jours sur 19) |
| Garde-fou | Part du 67 couverte par les communes prioritaires | 4,6 %, limite 10 % | - | mesure le coût du secondaire « où ». Monte si on gonfle la liste |
| Garde-fou | Taux de cause renseignée | 13,2 % (97 sur 735) | année entière | sans lui, la part involontaire a l'air solide alors qu'elle porte sur 13 % des feux |
| Garde-fou commun | Marge d'erreur de chaque KPI, à 95 % (bootstrap par jour) | Lawson 9,5 % à 28,8 % ; Firas 0 % à 50 % ; Denis 49,5 % à 69,4 % ; Franck −21 % à −2 % ([marges des KPI](../docs/analyse/marges-kpi.md)) | celle du KPI | dit si un écart entre deux règles ou deux années est plus grand que le hasard. Sans elle, 19 % et 23 % ont l'air différents |
| Garde-fou commun | Sensibilité : la conclusion du KPI principal dans 8 variantes de calcul | 8 sur 8 battent le hasard, borne basse comprise (de × 1,3 à × 3,0) | 2017-2025 | dit si la conclusion dépend d'un choix de calcul, d'un département ou de deux étés |
| Garde-fou commun | Nombre de départs (ou de causes connues) et plancher de 20 | - | celle du KPI | en dessous de 20, aucun taux n'est lu sur une saison seule : on cumule les saisons ou on écrit « à mesurer » |
| Contexte | Années non renseignées dans la BDIFF (12 sur 20 dans le 67) | - | - | dit si un taux est lisible, ne guide pas l'action |
| Contexte | Part des départs hors juin-septembre | 43,5 %, Grand Est | année entière | rappelle que la Météo des forêts ne couvre pas près de la moitié des feux |
| Contexte | Part des causes connues venant des Ardennes | 31 % (30 sur 97) | année entière | dit si un département fait le chiffre de la part involontaire |
| Contexte | Feux par an pour 10 000 ha de forêt, années renseignées | 67 : 0,54, 3e sur 10 | année entière | la Q5 parle de forêt comparable. Limite : la saisie BDIFF est inégale selon les départements |

14 indicateurs : 1 principal, 4 secondaires, 5 garde-fous, 4 de contexte. Au-delà, le jeu ne se lit plus en une fois.

### Écartés

| Indicateur | Venu de | Pourquoi écarté |
|---|---|---|
| Les 20 jours de FWI le plus haut de chaque saison, choisis après coup (32 % sur le test, avec 60 jours) | Lawson | il faut connaître toute la saison pour les choisir : un plafond théorique, pas une règle applicable |
| Nombre de jours en niveau « modéré » ou plus de la Météo des forêts | Lawson | dépend surtout de la météo de l'année. S'il double, personne ne fait rien de différent |
| Taux de départs couverts dans le 67 seul | Lawson | 13 départs sur 3 saisons : il se joue à un feu. Donné pour information |
| Concentration calculée sur toute la période (top 10 = 44 %) | Firas | classe et mesure sur les mêmes feux : toujours flatteur |
| Nombre de communes touchées par an | Firas | dépend surtout du nombre de feux saisis. Aucune décision ne change |
| Part d'origine humaine parmi les causes connues (98 %) | Denis | toujours près de 100 % : ne départage aucun levier |
| Classement des départements par nombre de feux BDIFF | Franck | mesure surtout la saisie : les Vosges font la moitié des feux de la région |
| Part humaine calculée sur tous les départs (13 %) | Denis | mélange « cause pas saisie » et « cause pas humaine ». C'est la mesure d'exemple du guide Power BI, et la valeur « Humaine » n'existe pas dans la BDIFF |

### Règles communes, fixées avant les calculs

- **Chaque taux dit sa période.** Le principal et la part involontaire comptent l'année entière, la part des communes prioritaires compte la saison feux du glossaire, de mars à octobre (les moyens fixes ne sont placés qu'en saison). On ne compare jamais directement deux taux de périodes différentes
- **Même table de feux pour tous** : `feux.csv` (#66), doublon de Haguenau retiré (B3), années vides « non renseigné », jamais 0 (P1)
- **Plancher de 20** départs ou causes connues pour lire un taux, partout
- **Années de calage et de test** : celles du journal du 19/11, pour toute règle calée sur les données
- **Toujours un nombre à côté d'un taux** : jours de renfort, départs, causes connues

### Référence, bruit et seuil d'alerte de chaque indicateur (séance 3)

Calculé le 08/12 sur la couche nettoyée (`python -m src.bruit`, #122). Résultats dans [`docs/analyse/bruit/`](../docs/analyse/bruit/) : `series.csv` (chaque indicateur saison par saison), `bruit.csv` (une ligne par indicateur), `blocs.csv`. La méthode (référence, historique, bruit, seuil d'alerte, « non estimable ») est dans le [journal](decisions.md) (08/12).

**Avant le bruit, la tendance.** Deux séries longues, de 2006 à 2025 :

- **la saisie de la BDIFF a une tendance**. Le nombre de départements avec des feux saisis monte : en moyenne 2,0 par an sur 2006-2010, 3,6 sur 2011-2015, 3,8 sur 2016-2020 et 7,8 sur 2021-2025 (corrélation de rang de 0,72 avec l'année, valeur p de 0,0003). Sur 2017-2025, la précision du KPI principal monte avec elle (corrélation de 0,93). C'est pour cela que tous les indicateurs qui comptent des feux sont lus sur **2020-2025** seulement
- **la météo n'a pas de tendance établie sur 20 ans**. Le nombre de jours où le FWI du Grand Est dépasse le seuil de la fiche (23,0) vaut en moyenne 2,0 jours par saison sur 2006-2010, 6,4 sur 2011-2015, 19,2 sur 2016-2020 et 8,8 sur 2021-2025 (corrélation de 0,33, valeur p de 0,15). Mais **2026 dépasse tout ce qu'on a vu** : 50 jours de mars à août, contre 5 en 2025. L'écart de 45 jours est au-delà de la plus forte variation de 2006-2025 (40 jours, de 2020 à 2021) : c'est une alerte. La règle de Q4 l'absorbe : le seuil recalé et le plafond ont tenu 2026 à 20 jours de renfort

| Indicateur | Rôle | Historique retenu | Tendance | Bruit (plus forte variation ; médiane) | Seuil d'alerte et décision liée | Dernière lecture |
|---|---|---|---|---|---|---|
| Taux de départs couverts (règle de Q4) | KPI principal | dans la [fiche de Lawson](#référence-bruit-et-seuil-dalerte-q3-q4-séance-3) | | | | |
| Feux de 1 ha ou plus couverts | KPI secondaire | 2020-2025 | - | **non estimable** : au moins 20 feux de 1 ha ou plus seulement en 2020 (44) et 2022 (34), deux saisons qui ne se suivent pas | pas de seuil. On lit plusieurs saisons cumulées | - |
| Part des départs dans les communes régulières | KPI secondaire | dans la [fiche de Firas](#référence-bruit-et-seuil-dalerte-q1) | | | | |
| Écart de départs couverts, seuil propre contre seuil régional (67) | KPI secondaire | dans la [fiche de Franck](#référence-bruit-et-seuil-dalerte-de-lécart-q5) | | | | |
| Part involontaire parmi les causes connues | KPI secondaire | dans la [fiche de Denis](#référence-bruit-et-seuil-dalerte-de-la-part-involontaire-séance-3) | | | | |
| Jours de renfort par saison (règle de Q4) | garde-fou | 2017-2025 (le FWI n'a pas de trou de saisie) | non (−0,58 ; p 0,10) | 20 jours (2020 → 2021) ; 5,5 | le plafond fixe le haut à 20 : il ne peut pas déraper vers le haut. L'alerte utile est sur la ligne suivante | 2026 : 20 contre 11 en 2025 : dans le bruit |
| Jours au-dessus du seuil recalé, avant le plafond | garde-fou | 2017-2025 | non (−0,54 ; p 0,13) | 67 jours (2020 → 2021) ; 23,5 | plus de 67 jours d'écart avec la saison précédente : le budget de 20 jours ne correspond plus à la saison, on en reparle avec le SDIS avant la suivante | 2026 (mars à août) : 60 contre 11 : dans le bruit, mais le plafond a coupé 40 jours |
| Jours de renfort dans le 67 : seuil propre moins seuil régional | garde-fou | dans la [fiche de Franck](#référence-bruit-et-seuil-dalerte-de-lécart-q5) | | | | |
| Précision (jours de renfort avec au moins un départ) | garde-fou | 2020-2025 | - | **non estimable** : 20 jours de renfort seulement en 2020, 2022 et 2023, une seule paire de saisons qui se suivent. Sur 2017-2025, la précision monte avec la saisie (voir plus haut) | pas de seuil. Lue sur plusieurs saisons cumulées : 74 % (14 jours sur 19) sur 2023-2025 avec le FWI seul | - |
| Taux de cause renseignée | garde-fou | dans la [fiche de Denis](#référence-bruit-et-seuil-dalerte-de-la-part-involontaire-séance-3) | | | | |
| Nombre de départs (Grand Est) | garde-fou commun | 2020-2025 | non (−0,80 ; p 0,10) | 119 départs (2022 → 2023) ; 105 | plus de 119 départs d'écart : on vérifie la saisie (départements renseignés) avant de lire un taux de la saison | 2025 : 58 contre 55 en 2023 : dans le bruit |
| Marge d'erreur, sensibilité, plancher de 20 | garde-fous communs | sans objet | - | ce sont des règles de lecture, pas des séries qui varient d'une saison à l'autre | - | - |
| Part du 67 couverte par les communes prioritaires | garde-fou | sans objet | - | ne bouge que si la liste change (4,6 % aujourd'hui, 8,3 % avec l'ancien top 10) | la limite de 10 % de l'objectif, fixée à l'avance : au-delà, on raccourcit la liste | - |
| Années non renseignées dans la BDIFF | contexte | 2006-2025 | oui (voir plus haut) | c'est la tendance de la saisie, la raison de l'historique 2020-2025 | pas de seuil : un contexte ne déclenche aucune décision | - |
| Part des départs hors juin-septembre | contexte | 2020-2025 | non (−0,60 ; p 0,28) | 52,1 points (2021 → 2022) ; 43,7 | pas de seuil : contexte | 2025 : 29,3 % contre 23,6 % en 2023 : dans le bruit |
| Part des causes connues venant des Ardennes | contexte | 2020-2025 | - | **non estimable** (mêmes saisons que la part involontaire) | pas de seuil : contexte | - |
| Feux par an pour 10 000 ha de forêt (67) | contexte | 2020-2025 | - | **non estimable** : le 67 n'a au moins 20 départs qu'en 2020 (22) et 2022 (28) | pas de seuil : contexte | - |

**Ce qu'on en retient**

- Sur 17 lignes, le bruit se mesure pour 6. Pour les autres, une saison seule n'a pas assez de départs. Là où il se mesure, il est **grand** : pour le KPI principal, la variation d'une saison à l'autre dépasse l'écart visé par l'objectif. Aucun de nos indicateurs ne se lit donc sur une saison seule. Ce sont le plancher de 20 et les marges d'erreur qui permettent de conclure, sur des saisons cumulées
- Les deux alertes viennent de **la saisie** (les causes renseignées en 2025) et de **la météo** (2026). Aucune ne vient d'un changement dans les feux eux-mêmes. Le plan d'attribution devra séparer ces trois causes
- Une information ne s'écrit qu'une fois. La référence, le bruit et le seuil d'alerte d'un KPI qui a sa fiche vont dans sa fiche, et sa ligne ici devient un renvoi, comme pour le KPI principal. Firas, Franck et Denis déplacent la leur quand ils l'écrivent dans leur fiche, sous un titre qui porte leur question (par exemple « Référence, bruit et seuil d'alerte (Q5) ») : deux titres identiques donneraient la même ancre, et les renvois tomberaient dans la mauvaise fiche

### À trancher en groupe pour la v1

- Le KPI principal : le seuil (proposé ici, c'est la question centrale de la commande), ou un principal par décision ?
- Le budget de jours de renfort : 20 par saison est supposé, le chiffre doit venir du SDIS 67 (#41)
- La part de résineux (journal du 20/11, proposition) : elle entre dans la règle de H3, donc dans le principal, pas comme indicateur à part
