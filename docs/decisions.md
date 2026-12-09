# Journal des décisions

Chaque décision du groupe est consignée ici, la plus récente en haut.
Tout changement de rôle doit y figurer.
Les décisions du cours de KPI (indicateurs, périodes, historique, objectifs) ont leur propre journal : [kpi/decisions.md](../kpi/decisions.md).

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

## 2026-12-09 - Recommandations revues avec le professeur

- **Décision :**
  - les recommandations sont classées par effort et impact (matrice), de la plus facile à la plus lourde : saisir la cause, prévention travaux puis particuliers, surveiller les communes régulières, règle FWI avec plafond
  - les communes se classent d'abord sur le nombre de saisons avec un départ, puis sur la surface brûlée. Il faut des départs sur au moins 2 saisons. Liste 2027 : Haguenau, Plaine, Niederbronn-les-Bains, Mertzwiller, Kutzenhausen (5,3 % de la surface du département)
  - la surface brûlée est donnée à côté du nombre de feux pour les causes (568 ha sur 629 pour les causes involontaires)
  - la règle FWI se juge sur les départs couverts et ceux laissés passer (97, 157 après épuisement du budget, 360 sous le seuil), et plus sur la comparaison avec des jours pris au hasard
  - le seuil régional n'est plus une recommandation, c'est un choix de méthode de la règle FWI
  - 2026 est « la saison la plus dangereuse jamais enregistrée dans nos données », et plus « depuis 2006 »
- **Raison :** retours du professeur le 09/12. Strasbourg avait 4 départs, tous en 2022 et de quelques m² : le nombre total de départs ne distingue pas un risque qui revient d'une année isolée (décomposition tendance, saisonnalité, résidus). Le professeur demande aussi une métrique de surface, une priorité entre les recommandations, et un indicateur pour chacune.
- **À savoir :** la nouvelle règle de classement a été écrite après avoir vu les départs de 2024-2025. Son test (3 départs sur 11 pour 4,6 % de la surface, contre 8,3 % avant) n'est donc pas aveugle. Il faudra la juger sur 2026 et 2027.
- **Alternatives écartées :** garder le top 10 par nombre de départs (il garde Strasbourg, Saulxures et Albé, qui n'ont eu des départs qu'une seule saison) ; une liste de 10 communes quoi qu'il arrive (après la 5e, toutes n'ont eu des départs qu'une saison).
- **Décidé par :** Denis et Lawson, après les retours du professeur. À relire par Firas, dont c'est l'indicateur (Q1).
- **Liens :** [réponse au SDIS](reponse-sdis.md), parties 1 et 2

## 2026-12-09 - Le modèle : une constellation, avec des dimensions en flocon

- **Décision :** on n'appelle plus notre modèle une étoile. C'est une constellation (ou schéma en galaxie) : deux tables de faits qui partagent des dimensions. Et ses dimensions sont en flocon : `dim_commune` pointe vers `dim_departement` et `dim_maille`, et `dim_commune_historique` vers `dim_commune`. Les deux tables de faits restent : `fait_feu` (un feu) et `fait_jour_departement` (un jour × un département). Elles partagent les dimensions date et département. Dans Power BI, le modèle est mis à plat en étoile (chaque dimension reliée directement aux faits). Le dossier `data/processed/etoile/` garde son nom, pour ne rien casser.
- **Raison :** le professeur nous a dit le 09/12 qu'une étoile n'a qu'une couche de dimensions autour des faits, et que notre schéma mélangeait étoile et flocon. Pour les deux faits : une table de feux ne peut pas contenir les jours sans feu, et notre indicateur principal compte les jours de renfort sans feu.
- **Alternatives écartées :** une seule table de faits au grain jour × département, avec le nombre de feux et la surface (on y perd la cause et la commune de chaque feu) ; aplatir le flocon dans le pipeline (Power BI le fait déjà, et Franck a confirmé sur #156 que ce n'est pas utile avant le rendu).
- **Décidé par :** Denis et Lawson ; relu par Franck sur #156, qui a proposé le mot « constellation ».
- **Liens :** [guide du projet](guide-du-projet.md), glossaire ; `src/etoile/`

## 2026-12-09 - Problématiques datées (SMART)

- **Décision :** les deux problématiques disent maintenant sur quelle période elles portent et quand la décision se prend :
  1. Pour la saison des feux 2027 (mars à octobre), sur quelles communes du Bas-Rhin et sur quelles causes de feu le SDIS 67 doit-il concentrer ses moyens humains et financiers, en décidant avant le 1er mars 2027 ?
  2. Pour la saison des feux 2027 (mars à octobre), à partir de quel niveau de danger le SDIS 67 doit-il lancer le dispositif renforcé pour couvrir le plus de départs de feu sans dépasser son budget de jours par saison, en fixant la règle avant le 1er mars 2027 ?
- **Raison :** le 09/12, le professeur a demandé des problématiques plus précises sur le temps, pour respecter la grille SMART. Le fond ne change pas, ni les réponses, ni les chiffres. La grille est dans l'[analyse globale](analyse/analyse-globale.md#nos-deux-problématiques).
- **Alternatives écartées :** mettre le budget de 20 jours dans la phrase (c'est une hypothèse tant que le SDIS ne l'a pas donné, #41 ; il reste dans le « Mesurable ») ; une échéance de mesure fin 2027 (la BDIFF 2027 ne sort qu'en 2028).
- **Décidé par :** Denis et Lawson, à la demande du professeur.
- **Liens :** [réponse au SDIS](reponse-sdis.md), [kpi/01](../kpi/01_diagnostic_objectifs.md), [fiche de cadrage](../powerbi/fiche-cadrage.md)

## 2026-12-08 - Deux problématiques : où, puis quand

- **Décision :** le projet répond à deux problématiques, une par demande du SDIS 67 :
  1. Où le SDIS 67 doit-il concentrer ses moyens, humains et financiers, contre les départs de feu ?
  2. À partir de quel niveau de danger le SDIS 67 doit-il lancer le dispositif renforcé, sans dépasser son budget ?

  La réponse au SDIS et le tableau de bord suivent cet ordre. Les questions Q1 à Q5 ne changent pas, elles sont rattachées à l'une ou à l'autre.
- **Raison :** au cours du 08/12, le professeur a demandé une problématique par demande du client, et une question derrière chaque visuel. Le SDIS pose deux questions, et elles n'appellent pas les mêmes décisions : où mettre les moyens, et quels jours renforcer.
- **Alternatives écartées :** une seule problématique « où et quand » (elle mélange deux décisions) ; garder le plan par question Q1 à Q5 (le SDIS n'y retrouve pas ses deux demandes).
- **Décidé par :** Denis et Lawson, à valider par Franck et Firas.
- **Liens :** #142, [réponse au SDIS](reponse-sdis.md), [analyse globale](analyse/analyse-globale.md), [fiche de cadrage](../powerbi/fiche-cadrage.md)

## 2026-11-25 - Q4 : tenir le budget de jours, protocole figé avant le calcul (proposition)

Déplacée dans le journal du dossier KPI : [kpi/decisions.md](../kpi/decisions.md).

## 2026-11-25 - Test de H3 : valeur de départ recalée et règle figée avant le test (proposition)

Déplacée dans le journal du dossier KPI : [kpi/decisions.md](../kpi/decisions.md).

## 2026-11-22 - Pipeline de nettoyage : CSV, table commune → maille et FWI moyen d'un département

- **Décision :**
  - les tables de travail sont en CSV, pas en Parquet
  - la table commune → maille est faite par Franck (#62, PR #89). Chaque commune va dans la maille qui contient son point : `representative_point()` calculé en Lambert 93 sur les contours de geo.api.gouv.fr (`python -m src.recuperation contours`, ajouté par Firas dans #73), sur la grille 13 × 22 de `fwi_grand-est_AAAA.nc`. On a 5 115 communes dans 139 mailles, dont 19 pour le 67
  - le FWI moyen d'un département est la moyenne sur ses communes, chaque commune avec la valeur de sa maille, pondérée par sa surface de forêt (`surface_foret_ha` de `foret_commune.csv`, #79). La moyenne simple, où chaque commune compte une fois, reste à côté pour vérifier que le choix ne change pas le résultat
  - les jours fériés, le calendrier scolaire et FIRMS ont été ajoutés à la récupération par Firas dans #73 (`python -m src.recuperation feries scolaire firms`). FIRMS demande une clé (`FIRMS_MAP_KEY` dans `.env`) : sans elle, la récupération et le nettoyage le sautent
- **Raison :** les tables sont petites, pas besoin d'ajouter pyarrow. Une seule maille par commune, c'est la règle F4. Pour la moyenne, j'avais d'abord répondu « moyenne simple » sur #58, le 19/11. Denis a fait remarquer sur #61 qu'avec elle, un village de plaine sans forêt pèse autant que Haguenau, alors qu'on parle d'un indice de feux de forêt. Firas était d'accord, et `foret_commune.csv` rend le calcul facile.
- **Ce que ça change :** de mars à octobre, sur 2016-2025, la moyenne pondérée est un peu plus basse, parce que la forêt est plutôt dans les zones plus fraîches. Dans le 67 : 5,99 au lieu de 6,31 ; dans les Vosges : 5,85 au lieu de 6,20. En moyenne l'écart est petit, mais certains jours il monte à 3,2 points dans le 67 et 5,8 dans les Ardennes. La fiche Copernicus prenait un rectangle de 24 mailles pour le 67 : ses chiffres seront recalculés.
- **Alternatives écartées :** Parquet (une dépendance de plus pour des tables petites) ; la maille qui couvre la plus grande part de la commune (calcul plus lourd) ; la moyenne des mailles dont le centre est dans le département (ne suit pas les communes, c'est ce que faisait la fiche Copernicus) ; la moyenne simple seule (voir la raison).
- **Décidé par :** Franck et Firas, en réponse au plan de nettoyage (#58). Pondération proposée par Denis sur #61.
- **Liens :** [plan de nettoyage](pipeline/plan-nettoyage.md), [règles de qualité](qualite/regles.md) (F4), #37, #58, #61, #62, #73, #79, #89
- **Reste ouvert :** le fuseau horaire de `Date de première alerte` dans la BDIFF. `definitions.pdf` dit seulement « date et heure où l'information d'un départ de feu parvient au CODIS ». On écrit « heure locale supposée (heure du CODIS), non vérifiée » et on pose la question au SDIS 67. Ça compte pour croiser avec FIRMS, qui est en UTC (règle N1) : si l'heure était en UTC, 21 feux sur 736 changeraient de jour (calcul de Firas).

## 2026-11-20 - Part de résineux : la forêt mixte compte pour moitié (proposition)

Déplacée dans le journal du dossier KPI : [kpi/decisions.md](../kpi/decisions.md).

## 2026-11-19 - Années de calage et de test, fixées avant les calculs (proposition)

Déplacée dans le journal du dossier KPI : [kpi/decisions.md](../kpi/decisions.md).

## 2026-11-18 - Arrivée d'un quatrième membre et nouvelle répartition

- **Décision :** Firas (firas.ja, @firasjaouahdoups3-glitch) rejoint le groupe en renfort sur le pipeline. Il prend le nettoyage et la consolidation (#37), fait son analyse individuelle de la commande (#35) et une fiche source, NASA FIRMS (#36). Lawson reste chef de projet et responsable sources, et reprend la matrice questions × sources (#8), qui relève des sources.
- **Changement de rôle :** l'environnement Python (#5) et les scripts de récupération (#38), prévus pour Franck, ont été faits par Lawson, qui avait déjà téléchargé et ouvert chaque source pour écrire les fiches. Franck n'a donc plus d'issue de pipeline en cours. Il garde la responsabilité pipeline et modèle (il relit #44, #45 et le nettoyage) et prend une nouvelle tâche, à choisir avec lui : la table commune → maille pour joindre le FWI de Copernicus aux feux, ou le modèle en étoile (rendu du 9/12).
- **Raison :** le pipeline est la partie la plus chargée pour la suite (récupérer, nettoyer, croiser cinq sources), alors que les sources sont déjà bien avancées. Les travaux individuels de Firas rendent sa contribution visible dans l'historique, comme pour les autres.
- **Alternatives écartées :** confier les sources à Firas pour séparer les rôles de chef de projet et de responsable sources. Il aurait dû reprendre un domaine presque terminé, pendant que le pipeline restait à une seule personne.
- **Décidé par :** le groupe.
- **Liens :** [README](../README.md), #5, #8, #35, #36, #37, #38, #44, #45

## 2026-11-18 - Décisions de la matrice questions × sources (exercice 3, partie B)

Une entrée numérotée par décision, comme le demande la consigne. Elles viennent de la [matrice](sources/matrice.md) (#47).

### D1 - Q2 : la cause des feux

- **Question :** Q2, quelle part des feux a une cause humaine ?
- **Manque :** la cause est vide pour 87 % des feux de la BDIFF (639 sur 736) ; aucune autre source ouverte ne la donne.
- **Décision :** approximer et collecter. On donne la répartition des causes sur les 13 % connus, en disant qu'elle n'est pas représentative, et on demande au SDIS 67 les causes par année et par type (#41).
- **Raison :** la cause est la seule façon de répondre à Q2 ; la demander feu par feu avec la commune poserait un problème de données personnelles (règles de qualité, partie 4).
- **Ce que ça coûte :** Q2 reste une réponse partielle, sans cause feu par feu.
- **Décidé par :** Lawson et Denis, le 18/11.

### D2 - Q4 : le coût du dispositif renforcé

- **Question :** Q4, combien coûte chaque seuil au regard du budget ?
- **Manque :** le coût d'une journée de renfort, le budget 2027 et le seuil actuel ne sont publiés nulle part.
- **Décision :** collecter auprès du SDIS 67 (#41, réponse visée le 28/11). Sans réponse, approximer avec les comptes OFGL (budget total du SDIS, frais de personnel 2025 : 71,9 M€), en ordre de grandeur.
- **Raison :** seul le SDIS a ces chiffres.
- **Ce que ça coûte :** sans réponse, le tableau seuil par seuil n'aura pas de montant en euros fiable.
- **Décidé par :** Lawson et Denis, le 18/11.

### D3 - Q5 : la surface forestière au niveau national

- **Question :** Q5, l'indice se comporte-t-il pareil dans le 67, le Grand Est et en France, à surface forestière comparable ?
- **Manque :** la BD Forêt se télécharge par département ; la France demande 96 fichiers et une jointure spatiale chacun.
- **Décision :** renoncer à la comparaison à surface égale au niveau national. Elle se fait sur les 10 départements du Grand Est. Au niveau national, on compare seulement le nombre de feux et les niveaux de danger.
- **Raison :** hors de portée dans le temps du projet.
- **Ce que ça coûte :** Q5 nationale moins fine.
- **Décidé par :** Lawson et Denis, le 18/11.

### D4 - Q3 et Q4 : l'historique de l'indice

- **Question :** Q3 et Q4, juger un seuil sur plusieurs années.
- **Manque :** la Météo des forêts n'a que 3 étés (2024 à 2026), de juin à septembre.
- **Décision :** approximer avec le FWI de Copernicus, tous les jours de 2006 à 2025, comme la BDIFF (déjà décidé le 17/11, ici rappelé pour la matrice). Les années de calage et de test sont celles de l'entrée du 19/11. On cale la correspondance FWI / niveaux officiels sur 2024-2026.
- **Raison :** c'est la seule source qui couvre toutes les années de la BDIFF, et toute l'année.
- **Correction du 22/11 :** l'entrée disait « de 2016 à 2025 » et « 10 ans ». Les fichiers téléchargés (#45) vont de 2006 à 2026, et l'entrée du 19/11 cale le FWI seul sur 2006-2016 : la période est donc 2006-2025. Repéré en relisant la partie A de Franck (#80), qui citait D4.
- **Ce que ça coûte :** le FWI n'est pas l'indice officiel de Météo-France.
- **Décidé par :** le groupe, le 17/11 ; rappel le 18/11.

### D5 - Q1, Q3, Q4 : les années vides de la BDIFF dans le Bas-Rhin

- **Question :** Q1, Q3 et Q4, qui comptent les départs de feu dans le 67.
- **Manque :** aucun feu dans le 67 en 2006, 2009, 2010, de 2012 à 2019 et en 2021, alors que les interventions des SIS montrent des centaines de feux de végétation par an.
- **Décision :** approximer. Les années non renseignées sont exclues des taux (règle P1 des règles de qualité), la règle de Q3 est testée sur tout le Grand Est, et on demande au SDIS 67 ses interventions feux de végétation 2020-2026 (date, commune, surface).
- **Raison :** compter ces années comme « 0 feu » fausserait tous les taux.
- **Ce que ça coûte :** les résultats sont moins propres au Bas-Rhin.
- **Décidé par :** Lawson et Denis, le 18/11.

### D6 - Noms des fichiers de l'exercice 3

- **Question :** où ranger la matrice et le journal.
- **Manque :** la consigne demande `docs/sources/matrice.md` et `docs/journal-des-decisions.md`.
- **Décision :** la matrice est renommée `docs/sources/matrice.md`. Le journal reste `docs/decisions.md`.
- **Raison :** le journal existe sous ce nom depuis le 16/11 et il est lié partout (README, glossaire, analyses).
- **Ce que ça coûte :** rien, à signaler à la prof au rendu.
- **Décidé par :** Denis, le 18/11, à valider par Lawson en relecture.

### D7 - Q1 et Q3 : le type de forêt et la part de résineux

- **Question :** Q1 (où partent les feux, par massif) et Q3 (la part de résineux du secteur, une des trois variables de H3).
- **Manque :** la BD Forêt du 67 vient de photos de 2007, 924 polygones (environ 10 000 ha) n'ont pas d'essence (« NR »), et il n'y a pas de code commune.
- **Décision :** approximer. On garde la BD Forêt de 2007 comme état des forêts du 67 ; la part de résineux d'un secteur se calcule sur les polygones dont l'essence est connue, et on affiche à côté la part de surface « NR ». Le rattachement aux communes se fait par jointure spatiale.
- **Raison :** c'est la seule source ouverte sur les essences ; une forêt change lentement, sauf coupes et tempêtes.
- **Ce que ça coûte :** les coupes et les replantations depuis 2007 ne sont pas vues ; un secteur avec beaucoup de « NR » aura une part de résineux peu fiable. Il faudra aussi les contours des communes (Admin Express) pour la jointure.
- **Décidé par :** Lawson, le 19/11, en tranchant les divergences de la matrice (à valider par le groupe en relecture de #47).

## 2026-11-18 - Q3 et H3 : chercher mieux que l'indice, pas prouver qu'il est mauvais

Déplacée dans le journal du dossier KPI : [kpi/decisions.md](../kpi/decisions.md).

## 2026-11-17 - Réduire l'analyse globale à 5 questions

- **Décision :** l'analyse globale passe de 10 questions sur 3 axes à 5 questions (Q1 à Q5). Les questions sur l'éloignement des casernes et la charge par centre sont mises de côté.
- **Raison :** 10 questions, c'était trop pour le temps du projet, et plusieurs se recoupaient. Les 5 restantes couvrent les deux décisions demandées par le SDIS (où mettre les moyens, quel seuil) et la comparaison avec le Grand Est et la France. Les questions mises de côté demandent des données d'intervention détaillées que nous n'avons pas.
- **Décidé par :** le groupe.
- **Liens :** [analyse globale](analyse/analyse-globale.md)

## 2026-11-17 - Historique de l'indice : passer par l'IFM

- **Décision :** pour étudier le seuil sur une dizaine d'années, nous reconstituerons l'historique du danger à partir des valeurs de l'IFM, converties en niveaux, en plus des niveaux officiels de la Météo des forêts.
- **Raison :** la Météo des forêts n'est publiée que depuis juin 2023 et ses archives publiques ne commencent que le 3 juin 2024, soit 3 saisons seulement (2024 à 2026). C'est trop court pour juger un seuil de façon fiable. L'historique sera reconstitué avec l'indice canadien (FWI) recalculé par Copernicus.
- **Alternatives écartées :** se limiter aux 3 saisons officielles disponibles (trop peu de jours avec feu dans le Bas-Rhin pour conclure) ; attendre que Météo-France publie l'IFM historique (jeu annoncé, pas encore disponible).
- **Décidé par :** le groupe, lors de la fusion des analyses.
- **Liens :** [analyse globale, points d'attention](analyse/analyse-globale.md#points-dattention), #7

## 2026-11-17 - Une analyse globale à partir des trois analyses individuelles

- **Décision :** les trois analyses individuelles sont conservées telles quelles (partie B, travail individuel) et fusionnées dans une analyse globale qui sert de référence pour la suite du projet. Les questions sont regroupées en 3 axes : où concentrer les moyens (A), à quel niveau déclencher (B), comment le Bas-Rhin se situe (C).
- **Raison :** les trois analyses se recoupaient largement ; une seule liste de questions est nécessaire pour construire la matrice questions × sources et l'inventaire.
- **Décidé par :** le groupe.
- **Liens :** [analyse globale](analyse/analyse-globale.md), #11, #12, #13

## 2026-11-17 - Glossaire : trois statuts de définition

- **Décision :** chaque terme du glossaire porte un statut : « vérifié » (source officielle citée), « définition du groupe » (convention de calcul à faire valider par le SDIS) ou « à vérifier ».
- **Raison :** distinguer ce qui est établi de ce que nous fixons nous-mêmes, notamment fausse alerte, feu manqué et jour avec feu, qui conditionnent tous les calculs sur le seuil.
- **Décidé par :** le groupe.
- **Liens :** [glossaire](glossaire.md), #6

## 2026-11-16 - Environnement Python : version 3.13 et versions figées

- **Décision :** le projet utilise Python 3.13. numpy (2.3.5) et scikit-learn (1.7.2) sont figés dans `requirements.txt`.
- **Raison :** sur un poste Windows 11 avec le Contrôle intelligent des applications actif, les bibliothèques compilées pour Python 3.15 et les toutes dernières versions de numpy et scikit-learn sont bloquées. Les versions retenues fonctionnent.
- **Alternatives écartées :** désactiver le Contrôle intelligent des applications (irréversible sans réinstaller Windows).
- **Décidé par :** le groupe.
- **Liens :** #5

## 2026-11-16 - Organisation du travail

- **Décision :** une issue par tâche, une branche par issue (`type/numero-sujet`), une pull request relue par un autre membre avant fusion dans `main`. Les tâches de l'exercice 1 sont réparties dans les issues #1 à #13.
- **Raison :** rendre visible dans l'historique qui a fait quoi et quand, et garder `main` stable.
- **Décidé par :** le groupe.
- **Liens :** [répartition des tâches](organisation/repartition-taches.md)

## 2026-11-16 - Répartition des rôles

- **Décision :**

  | Membre | Rôle |
  |---|---|
  | Lawson Robert (@lawsonboevirobert-boop) | Chef de projet + responsable sources |
  | Denis Wilson-Bahun (@wilsonDenis) | Responsable qualité et conformité |
  | Franck Kevin Tambou (@FranckTambou) | Responsable pipeline et modèle |

- **Raison :** le groupe compte trois membres ; comme le prévoit la consigne, le chef de projet prend aussi la responsabilité des sources.
- **Décidé par :** le groupe.
- **Liens :** [README](../README.md), #2
