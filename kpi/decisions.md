# Journal des décisions du dossier KPI

Les décisions du cours de KPI (UE01.B), la plus récente en haut : choix d'un indicateur, d'une période, d'un historique, d'un groupe de comparaison, objectifs abandonnés ou reportés, indicateurs impossibles à calculer. Les décisions du pipeline et de l'organisation restent dans le journal de l'UE01.A (`docs/decisions.md`). Les termes sont définis dans le [glossaire](glossaire.md).

Les entrées du 18/11 au 25/11 viennent du journal de l'UE01.A, déplacées ici le 08/12 sans changer leur contenu (seuls les liens ont été corrigés). Celle du 22/11 est différente : elle ne reprend que la partie d'une décision du pipeline qui touche aux indicateurs, et renvoie à l'entrée complète.

Modèle d'entrée :

```
## AAAA-MM-JJ - Titre court
- Décision :
- Raison :
- Alternatives écartées :
- Décidé par :
- Liens : (issues, PR, documents)
```

---

## 2026-12-08 - Dossier de ROI : compté en jours de renfort, deux baselines, horizon de 5 saisons (proposition)

- **Décision :**
  - **unité** : le jour de renfort. Aucun prix public d'une journée de renfort (#41) : tout est compté en jours, et on passe en euros en multipliant par ce prix. Le ROI est un rapport, il ne dépend pas du prix
  - **baseline** : la pratique actuelle, sans plafond. Le seuil du SDIS n'est pas publié : on fait le calcul deux fois, déclenchement au niveau « modéré ou plus », puis « élevé ou plus ». Avant 2024, la Météo des forêts n'existe pas : on la reconstitue avec le FWI du 67, au seuil qui donne autant de jours que le niveau visé, sur les jours de juin à septembre 2024-2026 où l'on a à la fois le niveau et le FWI (statut « estimé »)
  - **hypothèse critique** : la fréquence des étés comme 2026, seuls à faire économiser des jours avec la baseline « modéré ». Ajoutée le 08/12 après la relecture de Franck : corriger le calage de la baseline a fait passer les jours économisés de 5,9 à 1,1 par saison, et le ROI central de +0,89 à −0,38
  - **horizon** : 5 saisons, de 2027 à 2031. C'est assez pour lire le KPI sur des saisons cumulées (une saison seule est dans le bruit), et la règle est recalée chaque hiver de toute façon
  - **hypothèses** (en jours de renfort), fixées avant de lancer le calcul :
    - valeur d'un départ couvert : 2 (scénario prudent 5 ou 0,5, optimiste l'inverse, selon le sens défavorable au ROI) ;
    - mise en place : 3 (prudent 5, optimiste 1) ;
    - suivi chaque saison, mesure du KPI comprise : 1 (prudent 2, optimiste 0,5) ;
    - part du bénéfice la première saison : 50 % (prudent 25 %, optimiste 100 %).
- **Raison :** la consigne demande de dire quand on n'a pas l'information, de ne compter que ce que la recommandation ajoute à la baseline, et de donner un statut à chaque chiffre. Faire le calcul pour les deux seuils possibles évite de choisir celui qui arrange.
- **Alternatives écartées :**
  - inventer un prix de la journée en euros (aucune source) ;
  - une seule baseline au niveau « modéré » (c'est la plus favorable à la règle) ;
  - un horizon d'une saison (dans le bruit).
- **Décidé par :** Lawson, à valider par le groupe en relecture de la PR.
- **Liens :** #129, `python -m src.roi`, [dossier de ROI](05_roi.md)

## 2026-12-08 - Classement des objectifs : un en tête, deux reportés, un abandonné (proposition)

- **Décision :**
  - en tête : l'objectif 1, la règle de déclenchement de Q4 (Q3, Q4). C'est lui qui fait l'objet du dossier de ROI
  - reporté : l'objectif 4, la prévention ciblée sur la cause involontaire (Q2). Il repose sur 13,2 % de causes connues, une saisie des causes qui change et un bénéfice qui n'est qu'une hypothèse. Coût du report : une saison de plus sans prévention ciblée, avec un effet qu'on ne sait pas chiffrer
  - reporté : l'objectif 3, les moyens fixes dans les 10 communes prioritaires (Q1). La donnée manque (11 départs, saisons mesurées publiées en 2027 et 2028). Coût du report : le placement actuel est gardé, et la réponse n'arrive pas avant 2028
  - abandonné : l'action de l'objectif 2, un seuil propre au 67 (Q5). Elle fait moins bien que le seuil régional (−10 %, aucun tirage à +20 %). Coût : presque nul
- **Raison :** la méthode de la consigne. On reporte d'abord ce dont la donnée manque, puis on classe le reste en lisant l'impact et le coût ensemble, sans diviser l'un par l'autre. Le détail est dans le [classement](04_classement.md).
- **Alternatives écartées :**
  - mettre l'objectif 4 en tête, parce qu'il est le plus simple à expliquer (son bénéfice n'est pas mesuré) ;
  - classer l'objectif 3 sur ses 11 départs (marge de 0 % à 50 %).
- **Décidé par :** proposé par Lawson, à valider par le groupe en relecture de la PR.
- **Liens :** #127, [classement](04_classement.md)

## 2026-12-08 - Plan d'attribution : points de comparaison et période

- **Décision :**
  - **choix des jours** (la règle choisit-elle mieux les jours que la pratique actuelle ?) : on compare les deux règles sur les mêmes départs et la même saison, à jours égaux. La pratique actuelle, ce sont les jours où le SDIS 67 a réellement déclenché (journal des activations, à collecter, #41). À défaut, la règle « niveau modéré ou plus » de la Météo des forêts
  - **effet du renfort sur les feux** : point de comparaison principal, les **jours au-dessus du seuil mais après le plafond**, dans le 67 et les mêmes saisons. Ces jours ont le même danger que les jours de renfort, mais pas de renfort, parce que le budget est épuisé. Deux contrôles : les jours juste sous le seuil, et le **Haut-Rhin (68)** les mêmes jours
  - **critère pour un autre département**, fixé avant le calcul : ses feux de végétation des SIS suivent ceux du 67 (corrélation de rang d'au moins 0,7 sur les 13 années disponibles) et son FWI quotidien suit celui du 67 (corrélation d'au moins 0,9). Seul le 68 le passe (0,83 et 0,93). Les Vosges (0,66) et la Moselle (0,49) non
  - **période** : avant = 2017-2025 pour la règle (les saisons de la validation glissante), 2020-2025 pour tout ce qui compte des feux (historique du bruit, 08/12) ; après = les saisons 2027 à 2029, lues ensemble (une saison seule est dans le bruit)
- **Raison :** le cours demande un point de comparaison du même niveau de risque météo, de la même région, choisi avant les résultats, et dont la comparabilité est testée sur l'historique. Comparer deux règles sur les mêmes départs retire l'été et la saisie de la BDIFF. Pour les feux, les jours après le plafond sont les plus proches des jours de renfort (FWI moyen de 24,9 contre 23,2 sur 2017-2025), plus que les jours juste sous le seuil (14,5).
- **Ce qu'on avait déjà vu :** le critère du département a été écrit avant le calcul. Pour les jours, le test des jours juste sous le seuil a été fait en premier, en exploration, puis celui des jours après le plafond. On retient comme principal celui dont le FWI est le plus proche des jours de renfort, pas celui qui donne le résultat le plus commode : sur l'historique, aucun des deux ne se distingue des jours de renfort.
- **Alternatives écartées :**
  - la moyenne du Grand Est sans le 67 comme groupe de comparaison (des départements qui ne suivent pas le 67 : Ardennes à 0,15)
  - avant et après dans le 67 seul (l'été et la saisie changent d'une saison à l'autre)
  - lire une saison seule
- **Décidé par :** Lawson, à valider en relecture de la PR.
- **Liens :** #125, `python -m src.attribution`, [plan d'attribution](03_attribution.md)

## 2026-12-08 - Référence, historique retenu et bruit des indicateurs du jeu

- **Décision :**
  - **unité de temps** : la saison entière, sur la période de la fiche (l'année entière, ou mars à octobre). On compare toujours une saison entière à une autre : la saisonnalité à l'intérieur de l'année (juin contre août, semaine contre week-end) ne joue pas
  - **saison lisible** : son dénominateur atteint le plancher de 20 (départs, causes connues ou jours de renfort), comme pour tout taux du jeu
  - **référence** : la dernière saison lisible avant celle qu'on lit (2025 se compare à 2023, puisque 2024 n'a que 10 départs)
  - **tendance, avant le bruit** : corrélation de rang entre l'année et la valeur (tendance si la valeur p est sous 5 %), et moyennes par blocs de 5 ans quand la série est assez longue
  - **historique retenu** :
    - pour tout indicateur qui compte des feux de la BDIFF : **2020-2025**. Avant 2020, 1 à 5 départements sur 10 ont des feux saisis chaque année, et jamais les mêmes ; depuis 2020, 5 à 10. Une variation avant 2020 mesure surtout la saisie
    - pour les jours de renfort, qui ne dépendent que du FWI (complet, sans trou de saisie) : **2017-2025**, les saisons où la règle de Q4 est jugée sans avoir vu la saison
    - pour la tendance de la météo seule : 2006-2025
  - **bruit** : la plus forte variation, en valeur absolue, entre deux saisons lisibles qui se suivent. La variation médiane est donnée à côté. En dessous de 3 variations, le bruit est « non estimable »
  - **seuil d'alerte** : au-delà de la plus forte variation observée. Une variation égale à la plus forte déjà vue reste dans le bruit
- **Raison :** la consigne et la séance 3 : comparer des périodes équivalentes, vérifier d'abord la tendance, estimer le bruit sur une période où le niveau est stable, et dire « non estimable » plutôt qu'inventer un bruit. La saisie de la BDIFF est la plus grosse cause de variation qui n'a rien à voir avec les feux : le nombre de départements renseignés monte nettement (corrélation de rang de 0,72 avec l'année, valeur p de 0,0003 ; moyenne par bloc de 5 ans : 2,0, 3,6, 3,8, puis 7,8 départements).
- **Ce qu'on avait déjà vu :** les valeurs saison par saison du KPI principal étaient publiées depuis le 07/12 (#115), et les nombres de feux par an sont dans l'analyse des années (#112). La méthode a été écrite avant de calculer les variations et les seuils, et n'a pas été changée après.
- **Alternatives écartées :**
  - tout l'historique 2006-2025 pour les indicateurs de la BDIFF (la précision y monte avec la saisie : corrélation de 0,93 sur 2017-2025, alors qu'elle n'a pas de tendance mesurable depuis 2020)
  - une moyenne des trois saisons précédentes comme référence (avec 5 saisons lisibles, il n'y aurait presque aucune saison à lire)
  - comparer des mois entre eux (aucun indicateur du jeu ne se lit au mois)
  - un bruit estimé sur 1 ou 2 variations (une « plus forte variation » sur 2 valeurs ne veut rien dire)
- **Décidé par :** Lawson, à valider en relecture de la PR.
- **Liens :** #122, `python -m src.bruit`

## 2026-12-08 - Indicateurs impossibles à calculer : collecter, approximer ou renoncer

- **Décision :** pour chaque chiffre qu'on voudrait et qu'on n'a pas, un seul des trois choix :

| Ce qu'on voudrait | Pourquoi on ne l'a pas | Choix | Ce qu'on fait en attendant |
|---|---|---|---|
| le budget de jours de renfort et le coût d'une journée | aucune source publique ne le donne | **collecter** : demandé au SDIS 67 (#41) | budget supposé de 20 jours par saison, résultats donnés aussi pour 10 et 30 jours ([fiche du KPI principal](02_fiches_indicateurs.md)) |
| le seuil de déclenchement actuel du SDIS 67 | il n'est pas publié | **collecter** (#41) | on teste les deux valeurs possibles, « modéré » et « élevé » ([diagnostic](01_diagnostic_objectifs.md), hypothèse stratégique) |
| le niveau officiel de la Météo des forêts avant juin 2024 et hors juin-septembre | les archives publiques commencent le 3 juin 2024 et il n'y a pas de bulletin hors de la période de publication | **approximer** par le FWI de Copernicus | le biais est écrit dans chaque fiche qui s'en sert : ce n'est pas l'indice officiel |
| le niveau prévu la veille, sur toute la période | les prévisions de FWI ne sont pas dans nos sources | **approximer** par le FWI observé | biais écrit : il surestime ce qu'une règle réelle ferait |
| tous les départs de feu | les feux éteints vite ne sont pas toujours saisis dans la BDIFF | **approximer** par les feux de la BDIFF | une année vide est « non renseignée », jamais 0 (règle P1) |
| les causes des feux du 67 | 13 causes connues seulement | **approximer** par le Grand Est (97 causes connues) | le 67 est donné pour information ([fiche de Denis](02_fiches_indicateurs.md)) |
| les départs évités ou la surface épargnée grâce au renfort | aucun des jours de renfort simulés n'a eu lieu | **renoncer** pour le jeu v0 : un départ couvert n'est pas un départ éteint plus tôt | la mesure est conçue dans le plan d'attribution, une fois la règle appliquée |
| les feux de la saison 2026 | la BDIFF 2026 sortira en 2027 | **collecter** plus tard | la saison 2026 est décrite avec la Météo des forêts et le FWI, qui la couvrent déjà |

- **Raison :** la consigne demande de dire, pour un indicateur impossible à calculer, si on collecte, si on approxime ou si on renonce. Les choix étaient déjà faits, fiche par fiche ; ils sont réunis ici.
- **Décidé par :** le groupe, dans les fiches de la séance 2. Réunis par Lawson le 08/12.
- **Liens :** #41, #121, [fiches indicateurs](02_fiches_indicateurs.md)

## 2026-12-08 - Un journal et un glossaire propres au dossier KPI

- **Décision :** le dossier KPI a son journal (ce fichier) et son [glossaire](glossaire.md). Les cinq décisions du cours de KPI prises du 18/11 au 25/11 sont déplacées ici depuis le journal de l'UE01.A, qui garde leur titre et renvoie vers ce fichier. Le glossaire du dossier KPI définit les termes du cours, ceux de nos indicateurs et ceux de nos données, et tranche les définitions qui se contredisent.
- **Raison :** la consigne du dossier KPI ne lit que `kpi/` et demande les décisions et le glossaire du cours « dans `kpi/`, et pas seulement dans les fichiers d'UE01.A ». Une décision ne s'écrit qu'une fois : on la déplace au lieu de la copier.
- **Alternatives écartées :** copier les deux fichiers de `docs/` (chaque décision écrite deux fois) ; tout déplacer dans `kpi/` (le journal de l'UE01.A perdrait ses décisions de pipeline et d'organisation).
- **Décidé par :** Lawson. Glossaire relu par Denis (qualité).
- **Liens :** #121

## 2026-12-07 - Objectif 1 clos sans atteindre sa cible, objectif v1 sur la saison 2026

- **Décision :** l'objectif 1 (au moins 28 départs couverts sur 123 en 2023-2025) est clos, non atteint. On ne cherche pas une autre règle sur les mêmes années de test. Un objectif v1 le remplace : sur la saison 2026 du Grand Est, quand la BDIFF la publiera, la règle de Q4 couvre au moins 11 % des départs de l'année.
- **Raison :** le test de H3, figé avant le calcul, a tranché (24 départs contre 23 à jours égaux). Chercher une autre règle sur 2023-2025 reviendrait à choisir la règle en regardant la réponse. 11 % est la borne basse de la marge de la règle de Q4 sur 9 saisons. Le détail est dans le [point 6 de l'objectif](01_diagnostic_objectifs.md).
- **Alternatives écartées :** essayer d'autres variables sur les mêmes années de test ; garder l'objectif ouvert sans conclusion.
- **Décidé par :** Lawson, relu par Denis et Franck (#115).
- **Liens :** #99, #103, #114, #115

## 2026-12-07 - Marge d'erreur des KPI : bootstrap par jour, et le KPI principal jugé sur 9 saisons

- **Décision :**
  - chaque KPI est donné avec sa marge à 95 %. On retient le bootstrap par jour ; l'intervalle de Wilson est donné à côté
  - le critère « Robust » du KPI principal se juge avec la règle de Q4 en validation glissante (2017-2025, 614 départs) et dans 8 variantes de calcul : la conclusion tient si la règle bat le hasard, borne basse de la marge comprise
  - le critère « Accepted » se juge sur la construction de l'indicateur (unités et niveaux du SDIS, sources publiques, hypothèse du budget écrite avec les résultats pour 10, 20 et 30 jours), sans attendre une validation du SDIS
- **Raison :** les départs d'un même jour partagent la même météo et le même jour de renfort : ils ne sont pas indépendants, ce que suppose Wilson. Sur 3 saisons, la marge du KPI principal (9,5 % à 28,8 %) contient l'objectif : 3 saisons ne suffisent pas à juger une règle. La validation glissante juge chaque saison avec un seuil qui ne l'a pas vue.
- **Alternatives écartées :** Wilson seul (marge trop étroite, puisqu'il suppose des départs indépendants) ; rester sur les 3 saisons de test ; attendre la réponse du SDIS pour le critère « Accepted ».
- **Décidé par :** Lawson, relu par Denis et Franck (#115).
- **Liens :** #114, #115, [fiches indicateurs](02_fiches_indicateurs.md) (RACER de chaque fiche)

## 2026-11-25 - Q4 : tenir le budget de jours, protocole figé avant le calcul (proposition)

- **Décision :** pour transformer le FWI seul en jours de renfort, on compare quatre règles sur les années du FWI seul (calage 2006-2016, test 2017-2025, Grand Est) : seuil fixe, seuil fixe avec plafond de 20 jours par saison, seuil recalé avant chaque saison sur les 11 saisons précédentes, et les deux ensemble. On recommande celle qui couvre le plus de départs sans dépasser le budget dans aucune saison ; à moins de 5 % d'écart, la plus simple.
- **Raison :** H3 n'est pas validée (#99), donc la règle reste le FWI seul. Mais un seuil fixe ne tient pas le budget : calé pour 20 jours par saison sur 2006-2016, il en donne 44 sur 2017-2025. Sur 2023-2025, aucune saison ne dépasse le budget, donc un plafond ne s'y teste pas : on prend les années du FWI seul du journal du 19/11.
- **Alternatives écartées :** tester sur 2023-2025 (le plafond n'y joue jamais) ; un plafond qui garde les jours les plus chauds de la saison (il faut connaître la fin de la saison) ; un seuil propre au 67 (la fiche de Franck montre qu'il n'apporte rien).
- **Décidé par :** proposé par Lawson le 25/11, à valider par le groupe en relecture de la PR.
- **Liens :** [Q4 : tenir le budget](../docs/analyse/budget-jours-q4.md), [test de H3](../docs/analyse/test-h3.md), #86, #99, #102

## 2026-11-25 - Test de H3 : valeur de départ recalée et règle figée avant le test (proposition)

- **Décision :**
  - la valeur de départ du FWI seul se lit avec le FWI du pipeline, pondéré par la forêt (#91) : seuil 23,0 calé sur 2017-2022, 23 départs couverts sur 123 sur 2023-2025, 19 jours de renfort, précision 74 %. L'objectif devient au moins 28 départs sur 123 avec 19 jours au plus
  - la règle combinée de H3 est une régression de Poisson par secteur (communes d'un département dans une maille) et par jour, sur le FWI, le type de jour, l'historique du secteur et la part de résineux. Le score d'un jour est le nombre de départs attendus dans le Grand Est ; on renforce au-dessus d'un seuil calé pour 20 jours par saison
  - calage de septembre 2017 à 2022 (le calendrier scolaire commence à la rentrée 2017), seuil sur les saisons 2018-2022. La règle calée est commitée dans `docs/analyse/h3/regle-calee.json` avant tout calcul sur 2023-2025
  - le critère est celui de l'objectif : H3 validée si la règle couvre au moins 28 départs sur 123 avec 19 jours au plus
- **Raison :** remarque de Firas sur #94 : comparer la règle combinée à l'ancien calcul du FWI seul reviendrait à comparer deux méthodes. Figer la règle et le critère avant le test, et le montrer par un commit, évite de choisir après coup la version qui arrange. Le secteur est le plus petit endroit où l'on a le FWI, le calendrier et le statut de la BDIFF ; l'historique et la part de résineux varient d'un secteur à l'autre, alors qu'ils ne varient presque pas entre 10 départements.
- **Alternatives écartées :** une règle par département (l'historique et les résineux sur 10 valeurs seulement) ; une règle par commune (5 115 communes, presque toutes sans aucun feu) ; une grille de points faite à la main (des poids choisis sans données) ; ajouter tout de suite un plafond de jours (une autre question, à tester ensuite) ; garder 21 % comme valeur de départ (ancienne méthode).
- **Décidé par :** proposé par Lawson le 25/11, à valider par le groupe en relecture de la PR.
- **Liens :** [test de H3](../docs/analyse/test-h3.md), [le seuil et le KPI](../docs/analyse/seuil-et-kpi.md), #94, #98

## 2026-11-22 - FWI moyen d'un département : pondéré par la forêt de ses communes

- **Décision :** le FWI d'un département, celui que lisent le KPI principal, la fiche de Franck et le ROI, est la moyenne du FWI de ses communes (chaque commune prend la valeur de sa maille), pondérée par leur surface de forêt (`surface_foret_ha` de `foret_commune.csv`). Le FWI du Grand Est pondère ensuite chaque département par sa forêt. La moyenne simple reste calculée à côté, pour vérifier que le choix ne change pas le résultat
- **Raison :** on parle d'un indice de feux de forêt. Avec la moyenne simple, un village de plaine sans forêt pèse autant que Haguenau (remarque de Denis sur #61)
- **Ce que ça change :** la moyenne pondérée est un peu plus basse (5,99 au lieu de 6,31 dans le 67, de mars à octobre 2016-2025). Pour le KPI de Franck, les deux moyennes donnent la même conclusion (tableau « Valeur de départ » de sa fiche)
- **Décidé par :** Franck et Firas, pondération proposée par Denis
- **Liens :** #61, #89, #91. C'est une partie d'une décision du pipeline : l'entrée complète (format des tables, table commune → maille) est dans le [journal de l'UE01.A](../docs/decisions.md), 22/11

## 2026-11-20 - Part de résineux : la forêt mixte compte pour moitié (proposition)

- **Décision :** pour la 3ᵉ variable de H3, la part de résineux d'une commune est `(conifères + 0,5 × mixte) ÷ forêt avec couvert arboré` (colonne `part_resineux` de `foret_commune.csv`). La version sans la forêt mixte (`part_resineux_stricte`) est gardée en test de sensibilité : on refait le test de H3 avec elle, et on dit si le résultat change.
- **Raison :** la forêt mixte pèse lourd dans l'est du Grand Est : 22 % de la forêt avec couvert dans le 67, 25 % dans le 68, 21 % dans le 88. L'ignorer sous-estime les résineux : dans le 67, 27,8 % sans elle, 38,7 % en la comptant à moitié. Une forêt mixte contient des conifères. 0,5 est le milieu, faute de mieux.
- **Ce qui reste à vérifier :** la définition exacte du « mixte » dans le descriptif de contenu de la BD Forêt V2 (part de conifères dans une forêt mixte). Si elle donne une fourchette, on prend son milieu à la place de 0,5. Le lien de l'IGN vers le descriptif (`DC_BDForet_2-0.pdf`) redirige aujourd'hui vers une autre page.
- **Pourquoi l'écrire maintenant :** avant de caler la règle de H3 sur 2017-2022 (entrée du 19/11), sinon on risque de choisir la version qui arrange le résultat.
- **Alternatives écartées :** ignorer la forêt mixte (sous-estime les résineux) ; la compter en entier (surestime) ; une variable « mixte » à part dans la règle de H3 (une 4ᵉ variable, contre la décision du 18/11 de s'en tenir à 3).
- **Décidé par :** proposé par Denis et Firas sur #79, à valider par le groupe.
- **Liens :** [règles de qualité](../docs/qualite/regles.md) (BD Forêt), [fiche BD Forêt](../docs/sources/fiche-bd-foret.md), #37, #79

## 2026-11-19 - Années de calage et de test, fixées avant les calculs (proposition)

- **Décision :** on juge toute règle de déclenchement sur des années qui n'ont pas servi à la caler. FWI seul : calage 2006-2016, test 2017-2025. Règle combinée de H3 (elle a besoin des vacances scolaires, connues à partir de 2017-2018) : calage 2017-2022, test 2023-2025, sur tout le Grand Est. Le Bas-Rhin seul est donné pour information. Les « N meilleurs jours de la saison » ne servent que de maximum théorique, jamais de valeur de départ.
- **Raison :** relecture de Denis sur #56. Choisir les meilleurs jours d'une saison suppose de la connaître en entier. Et le 67 n'a que 14 départs saisis sur 2023-2025 : un résultat sur le 67 seul se jouerait à un ou deux feux. Fixer les années avant de calculer évite de choisir celles qui arrangent.
- **Ce qu'on a déjà vu :** la part des feux du week-end (29,3 %, pour 28,6 % des jours) a été calculée sur toutes les années, avant cette décision. On le signale ; le test de H3 se fera quand même sur 2023-2025.
- **Alternatives écartées :** caler et tester sur les mêmes années (résultat trop optimiste) ; tester sur le 67 seul (trop peu de feux) ; un objectif mesuré sur la saison 2027 (la BDIFF 2027 sort en 2028).
- **Décidé par :** proposé par Lawson et Denis le 19/11, à valider par le groupe en relecture de #56.
- **Liens :** [le seuil et le KPI](../docs/analyse/seuil-et-kpi.md), [analyse globale](../docs/analyse/analyse-globale.md) (H3), #40, #56

## 2026-11-18 - Q3 et H3 : chercher mieux que l'indice, pas prouver qu'il est mauvais

- **Décision :** Q3 ne mesure plus si l'indice est fiable. Elle cherche si trois variables hors météo aident à prévoir les départs de feu en plus de l'indice : le type de jour (week-end, férié, vacances scolaires), l'historique de départs du secteur et la part de résineux. H3 devient : la règle combinée couvre au moins 20 % de départs en plus que l'indice seul, à nombre de jours de renfort égal. Les fausses alertes, les feux manqués et leur gravité passent dans Q4.
- **Raison :** retour de la prof le 18/11 : l'ancienne H3 (« plus l'indice est élevé, plus il y a de feux, mais le lien est faible ») ne prouve rien, puisque le SDIS nous a déjà dit que l'indice déclenche mal. Il faut proposer mieux que l'indice, avec des variables qui ne sont pas dans son calcul (l'indice n'utilise que la température, l'humidité, le vent et la pluie). Les trois variables retenues expliquent des départs (les causes connues sont presque toutes humaines), le SDIS peut agir dessus (quand et où renforcer) et on a les données : BDIFF, BD Forêt, jours fériés, calendrier scolaire.
- **Comment on la teste :** règle calée sur 2017-2022 et vérifiée sur 2023-2025, sur les départements du Grand Est (le Bas-Rhin seul a trop d'années non renseignées dans la BDIFF, et le calendrier scolaire commence en 2017-2018). Le seuil de 20 % est fixé ici, avant tout calcul. On a déjà vu les chiffres de la saison 2025 dans le Bas-Rhin (6 feux sur 9 un jour « faible » ; 5 sur 8 sans le doublon de Haguenau du 13/08/2025, corrigé le 20/11 d'après la table jour × département de #74), donc 2025 seule ne compte pas comme preuve.
- **Alternatives écartées :** garder l'ancienne H3 (ne prouve rien) ; ajouter le vent ou la sécheresse (déjà dans l'indice) ; l'interface habitat-forêt (demande les contours des communes et la population, plus long à construire, gardée en réserve).
- **Décidé par :** proposé par Denis après le retour de la prof, à valider par le groupe en relecture de la PR.
- **Liens :** [analyse globale](../docs/analyse/analyse-globale.md), [glossaire](glossaire.md), [fiche jours fériés](../docs/sources/fiche-jours-feries.md), [fiche calendrier scolaire](../docs/sources/fiche-calendrier-scolaire.md), #40
