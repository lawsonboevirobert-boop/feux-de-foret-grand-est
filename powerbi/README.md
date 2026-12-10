# Tableau de bord Power BI (UE01.C)

Le tableau de bord du SDIS 67, en projet Power BI (`.pbip`) : le modèle, les requêtes, les mesures et les 7 pages sont en fichiers texte, lisibles et relus dans git comme le reste du dépôt.

Power BI lit le modèle en étoile du pipeline (`data/processed/etoile/`, #76) : les règles de nettoyage ne sont écrites qu'à un seul endroit, dans `src/`. Seul le nom des communes vient encore du COG brut, pour l'affichage.

| Fichier | Contenu |
|---|---|
| `projet/TableauDeBord-SDIS67.pbip` | **le projet à ouvrir dans Power BI Desktop** |
| `projet/TableauDeBord-SDIS67.SemanticModel/` | le modèle : tables, colonnes, mesures, relations, requêtes Power Query (format TMDL) |
| `projet/TableauDeBord-SDIS67.Report/` | le rapport : l'accueil, les 7 pages numérotées et leurs visuels (format PBIR) |
| `fiche-cadrage.md` | la fiche de cadrage du guide, remplie : décideur, décision, 3 questions, KPI, sources |
| `requetes/`, `mesures.dax` | les mêmes requêtes et mesures en copie lisible, pour les relire ou les refaire à la main (parties 1 à 3) |
| `theme_hetic.json` | le thème aux couleurs HETIC |

## 0. Ouvrir le projet (le plus simple)

1. Avoir les données sur sa machine, depuis la racine du dépôt :
   - `python -m src.recuperation` (les sources dans `data/raw/`)
   - `python -m src.nettoyage` (les tables propres dans `data/processed/`)
   - `python -m src.etoile` (le modèle en étoile dans `data/processed/etoile/`, que Power BI lit)
2. Ouvrir `projet/TableauDeBord-SDIS67.pbip` dans Power BI Desktop (version de 2026).
3. Accueil > Transformer les données > Modifier les paramètres : remplacer le chemin neutre `C:\chemin\vers\feux-de-foret-grand-est\` de `DossierProjet` par le chemin du dépôt sur sa machine, avec le `\` à la fin.
4. Accueil > Actualiser. À la première actualisation, Power BI peut demander le niveau de confidentialité des sources (les CSV de l'étoile et le COG) : mettre « Professionnel » (« Organisationnel » selon la version) partout, sinon rien ne se charge.
5. Enregistrer (Ctrl+S) : Power BI réécrit les fichiers du projet, on les commite sur une branche comme le reste.

À ne jamais commiter :
- le dossier `.pbi/` et les fichiers `.pbix` : ils contiennent les données (exclus par le `.gitignore`)
- son propre chemin dans `DossierProjet` : le dépôt est public. Avant de commiter, remettre `C:\chemin\vers\feux-de-foret-grand-est\`, et vérifier avec `git diff` que `expressions.tmdl` ne contient pas son nom d'utilisateur

Les parties 1 à 4 ci-dessous expliquent comment le même tableau de bord se monte à la main : utile pour comprendre chaque étape, ou si le projet ne s'ouvre pas.

Le modèle : le pipeline (`data/processed/etoile/`) donne les deux tables de faits principales, `Incendies` (de `fait_feu`) et `MeteoForets` (de `fait_jour_departement`, comme `JoursFWI`), et leurs dimensions. C'est une constellation : deux faits qui partagent la date et le département, avec des dimensions en flocon (la commune pointe vers son département et sa maille FWI). Les autres tables (`InterventionsSIS`, `RegleSaisons`, `RegleResultats`, `SISFrance`, `MeteoFrance`, `DepartementsFrance`) lisent directement `data/processed/`, `data/raw/` ou `docs/analyse/`, et `Seuil` et `SeuilFWI` sont des paramètres reliés à rien. Les faire entrer dans le pipeline est à faire après le rendu (#151). Power BI met le flocon à plat en étoile : chaque dimension est reliée directement aux faits, sur un seul niveau, et `Communes` n'est pas reliée à `Departements`. Deux tables de faits, parce qu'une table de feux ne peut pas contenir les jours sans feu, dont on a besoin pour compter les jours de renfort sans feu.

| Table Power BI | Table de l'étoile | Une ligne = |
|---|---|---|
| Incendies (faits) | `fait_feu`, plus le niveau de la Météo des forêts du jour | un feu (735) |
| MeteoForets (faits) | `fait_jour_departement`, les jours où le bulletin est publié | un jour x un département, juin à septembre depuis 2024 |
| Calendrier | `dim_date`, plus le FWI moyen du Grand Est du jour | un jour, 2006-2026 |
| Departements | `dim_departement` | un des 10 départements |
| Communes | `dim_commune`, plus le nom du COG | une des 5 115 communes |
| Causes | `dim_cause` | une cause (« Non renseignée » quand elle est vide) |
| InterventionsSIS (faits) | `data/processed/interventions_sis.csv` (pas dans l'étoile), Grand Est | un département et une année, 2008-2024 |
| Seuil | (paramètre) | un niveau de la Météo des forêts, pour la page Quand |
| SeuilFWI | (paramètre) | un seuil de FWI (mesures « (FWI) », sans page depuis #143) |
| RegleSaisons (faits) | `docs/analyse/q4/jours-par-saison.csv`, budget de 20 jours | une règle de renfort et une saison, 2017-2025 |
| RegleResultats (faits) | `docs/analyse/q4/resultats.csv`, budget de 20 jours, Grand Est | une des 4 règles de renfort |
| JoursFWI (faits) | `fait_jour_departement`, années où la BDIFF est renseignée, avec un niveau de danger tiré du FWI | un jour x un département, 2006-2025 (31 413) |
| DepartementsFrance | `data/raw/cog/v_departement_2026.csv` (COG 2026 de l'INSEE) | un des 101 départements français, avec sa région |
| SISFrance (faits) | `data/processed/interventions_sis.csv`, toute la France | un département et une année, 2008-2024 |
| MeteoFrance (faits) | `data/processed/meteo_des_forets.csv`, toute la France, juin à septembre | un jour x un département, 2024-2026 |

```
              Communes      Causes
                  \           /
   Calendrier --- Incendies --- Departements
        \                          /
         `------ MeteoForets -----'
```

## 1. Power Query : importer et nettoyer

1. Accueil > Transformer les données (Power Query s'ouvre).
2. Pour chaque fichier de `requetes/`, dans l'ordre :
   - Accueil > Nouvelle source > Requête vide
   - Accueil > Éditeur avancé, tout effacer, coller le contenu du fichier
   - renommer la requête (volet de gauche) avec le nom du fichier sans le numéro : `DossierProjet`, `LireEtoile`, `JoursDepartement`, `Incendies`, `MeteoForets`, `Communes`, `Departements`, `Causes`, `Seuil`, `Calendrier`, `SeuilFWI`, `InterventionsSIS`, `RegleSaisons`, `RegleResultats`, `JoursFWI`, `DepartementsFrance`, `SISFrance`, `MeteoFrance`
3. Dans `DossierProjet`, vérifier le chemin du dépôt (avec le `\` à la fin).
4. Clic droit sur `LireEtoile` (une fonction) puis sur `JoursDepartement` > décocher « Activer le chargement » (ce sont des étapes intermédiaires).
5. Si Power BI demande un niveau de confidentialité : « Organisationnel » pour tous les fichiers.
6. Fermer et appliquer.

## 2. Vue Modèle : relier les tables

1. Calendrier vient de la requête `Calendrier` (partie 1), plus d'une table DAX.
2. Calendrier : Outils de table > Marquer comme table de dates > colonne `Date`. Colonne `Mois` : Trier par colonne > `N° Mois`. `SeuilFWI[Seuil de FWI]` : Trier par colonne > `Ordre`.
3. Vue Modèle (3e icône à gauche). Créer ces relations, toutes en « un à plusieurs » (1 côté dimension), filtrage dans un seul sens :

| Dimension (1) | Faits (*) |
|---|---|
| `Calendrier[Date]` | `Incendies[Date]` |
| `Calendrier[Date]` | `MeteoForets[Date]` |
| `Departements[Code département]` | `Incendies[Code département]` |
| `Departements[Code département]` | `MeteoForets[Code département]` |
| `Calendrier[Date]` | `JoursFWI[Date]` |
| `Departements[Code département]` | `JoursFWI[Code département]` |
| `Communes[Code commune]` | `Incendies[Code commune]` |
| `Causes[Cause]` | `Incendies[Cause]` |
| `Departements[Code département]` | `InterventionsSIS[Code département]` |
| `DepartementsFrance[Code département]` | `SISFrance[Code département]` |
| `DepartementsFrance[Code département]` | `MeteoFrance[Code département]` |

Ne pas relier `Communes` à `Departements`, ni `Seuil`, `SeuilFWI`, `RegleSaisons` ou `RegleResultats` à quoi que ce soit. Power BI crée parfois des relations tout seul : supprimer celles qui ne sont pas dans le tableau.

4. `Departements[Lieu]` : Outils de colonne > Catégorie de données > Département (ou Lieu). `Seuil[Niveau de déclenchement]` : Trier par colonne > `Niveau`. `DepartementsFrance[Lieu]` : Catégorie de données > État ou province. `MeteoFrance[Niveau du bulletin]` : Trier par colonne > `Niveau`.

## 3. Mesures DAX

Clic droit sur la table `Incendies` > Nouvelle mesure, puis coller chaque mesure de `mesures.dax`, une à la fois. Régler le format indiqué en commentaire (Outils de mesure).

## 4. Thème et pages

Affichage > Thèmes > Parcourir les thèmes > `theme_hetic.json`.

Sur chaque page, la même grille (1 280 x 720, marges de 16 px, lecture en Z) :

- un bandeau vert en haut : le message de la page, et dessous une ligne qui dit comment la lire (source, période, ce que veut dire une case vide)
- à gauche, les segments en liste déroulante, et les sources en bas. Quand 2026 est choisie, un message y explique pourquoi les feux manquent (mesure `Message 2026`)
- en haut, 4 indicateurs en gros chiffres ; en dessous, les graphiques et les tableaux
- chaque visuel dans une carte blanche aux coins arrondis, sur un fond gris clair
- uniquement du vert : les barres ont un dégradé, vert pâle pour les petites valeurs, vert foncé pour les grandes. Chaque barre affiche sa valeur, donc la couleur ne porte jamais seule l'information
- les tableaux ont un en-tête vert et des colonnes qui remplissent la largeur
- aucune case vide : chaque carte et chaque colonne de taux passe par une mesure « (texte) », qui donne la valeur au format français, ou un mot qui dit pourquoi elle manque (« publié en 2027 », « aucun feu saisi », « trop peu de causes », « aucun feu », « aucun jour », « non comparable »). Un vrai zéro s'affiche 0 (une année renseignée sans feu au bulletin, par exemple)
- un bouton « Accueil » en haut à droite de chaque page (Ctrl+clic dans Power BI Desktop, clic simple une fois publié)

### Accueil (pour la direction)

Titre : **Saison des feux 2027 : où concentrer les moyens, et quand lancer le dispositif renforcé**

- deux colonnes, une par question du SDIS : « Où concentrer les moyens ? » (réponse : Haguenau d'abord, puis 4 communes régulières) et « Quand lancer le renfort ? » (réponse : sur l'indice FWI, avec un seuil recalé chaque hiver)
- 2 chiffres dans chaque colonne. Pour l'Où : 27,3 % des départs 2024-2025 du Bas-Rhin dans les communes régulières (3 sur 11, à tester en 2027) et 4,6 % de la surface du département. Pour le Quand : 97 départs sur 614 couverts en 131 jours par la règle FWI recommandée (2017-2025) et 62 jours de renfort sur 69 sans aucun feu au niveau « modéré ». Ces mesures sont fixées sur leur périmètre (mesures « Accueil : … »)
- un bandeau « Avant tout le reste : faire saisir la cause après chaque intervention » (13 % des feux ont une cause saisie ; quand elle l'est, 60 % sont involontaires)
- 7 tuiles vers les pages numérotées, chacune avec la question à laquelle répond la page. Le clic passe par un bouton transparent posé sur la tuile
- le coût d'une journée de renfort et le budget ne sont plus sur l'Accueil : ils sont dans « Ce qu'il nous faut de vous », page Réponses 2027

Chaque page porte une question en titre et sa réponse juste en dessous ; chaque visuel a aussi une question en titre (`fiche-cadrage.md`).

### Page 1 · Contexte

Titre : **Où en est le Bas-Rhin par rapport au Grand Est ?**

- segments : `Calendrier[Année]`, `Departements[Département]`, `Causes[Cause]` (aucun visuel par commune sur cette page)
- 4 cartes : `Nb feux`, `Évolution vs N-1` (titre tiré de la mesure `Titre évolution` : « Évolution 2025 / 2024 » sans année choisie), `Surface brûlée (ha)`, `Part hors juin-septembre`
- histogramme du haut : `Feux de végétation (SIS)` par `InterventionsSIS[Année]`, la série qui se compare d'une année à l'autre (2008-2009 et 2014-2024)
- histogramme du bas : `Nb feux` (BDIFF) par `Calendrier[Année]`, avec `Départements renseignés` en infobulle : la hauteur des barres dépend aussi de la saisie (2 départements en 2018, 10 en 2025). Pas de second axe : deux échelles sur un même graphique trompent la lecture
- barres horizontales triées : `Nb feux` par `Departements[Département]`

### Page 2 · Où

Titre : **Où concentrer les moyens contre les départs de feu ?**

- segments : année, département. Pas de segment de cause
- carte « Communes régulières » : `Secteurs prioritaires 67, 2024-2025` (27,3 %, toujours sur le Bas-Rhin et 2024-2025, quels que soient les segments)
- 3 cartes : `Part involontaire (causes connues)` (60 %, 58 sur 97), `Surface involontaire (texte)` (568 ha sur 629) et `Part cause connue` (97 sur 735, 13 %)
- tableau des communes du Bas-Rhin, « Quelles communes surveiller en 2027 ? (régularité, puis surface) » : `Communes[Commune]`, `Saisons avec un départ` (de mars à octobre, depuis 2020), `Surface brûlée depuis 2020 (ha)`, `Dans la liste 2027` (la liste de la réponse au SDIS), `Secteur 2020-2023` (classés sur 2020-2023, mesurés en 2024-2025), `Feux saisis dans le Bas-Rhin`. Trié sur les saisons, puis sur la surface : Haguenau (3 saisons, 12,4 ha), puis Plaine, Niederbronn-les-Bains, Mertzwiller et Kutzenhausen (2 saisons)
- barres triées, « Sur quelle cause mettre l'argent de la prévention ? » : `Nb causes connues` par `Causes[Cause]`, pour que les 638 feux sans cause n'écrasent pas le graphique
- barres triées, « Et en hectares ? » : `Part de la surface (causes connues)` par `Causes[Cause]` (travaux 59 %, particuliers 32 %, malveillance 6 %, accidentelle 3 %), la surface en hectares en infobulle
- interactions coupées (Format > Modifier les interactions, « Aucun ») entre les deux graphiques des causes et le tableau des communes, dans les deux sens, et des communes vers les cartes des causes. Les segments Année et Département ne filtrent pas non plus le tableau des communes : sinon, une année avec peu de feux suffirait à relier une cause à une commune. La cause ne se lit jamais par commune (`docs/qualite/regles.md`). Dans le projet, c'est `visualInteractions` dans `pages/Ou/page.json`

### Page 3 · Quand

Titre : **À partir de quel niveau de danger lancer le renfort ?**

- segment : `Seuil[Niveau de déclenchement]` en sélection unique, plus le département
- 3 cartes de la Météo des forêts : `Jours de renfort`, `Taux couverts (Météo des forêts)`, `Précision` ; une carte de la règle recommandée : `Taux couverts (règle recommandée)` (15,8 %)
- histogramme, « Combien de feux partent quand le bulletin n'est pas publié ? » : `Nb feux` par `Calendrier[Mois]` (mars et avril : beaucoup de feux, pas encore de bulletin)
- histogramme, « Les feux partent-ils les jours annoncés dangereux ? » : `Feux un jour de bulletin` par `Incendies[Niveau du jour]` : seulement les feux partis un jour de bulletin (37 faible, 8 modéré, 1 élevé), sinon les 689 feux sans bulletin écrasent le graphique
- histogramme empilé, « Départs couverts et laissés passer par la règle, par saison » : `Départs couverts (règle)`, `Départs laissés passer, budget épuisé` et `Départs laissés passer, sous le seuil` par `RegleSaisons[Saison]` (97 + 157 + 360 = 614 sur 2017-2025 ; 85 laissés passer faute de budget en 2020, 46 en 2022). Les jours de renfort de la saison en infobulle
- tableau, « Dans le budget, quelle règle couvre le plus de départs ? » : les 4 règles de `RegleResultats`, avec les départs couverts, la part couverte, les jours, les jours de la saison la plus chargée et les saisons au-dessus de 20 jours
- les tables `RegleSaisons` et `RegleResultats` ne sont reliées à rien : les segments de la page ne les filtrent pas

### Page 4 · Détails

Titre : **Quels feux, quels mois, à quel niveau de danger ?**

- segments : année, département
- 4 cartes : `Part des feux de moins de 1 ha` (72,2 %), `Part de la surface, feux de 10 ha ou plus` (72,6 %), `Mois le plus touché` (juillet), `Part des jours avec feu, très élevé` (26,7 %, 35 jours sur 131, toujours affiché avec l'effectif)
- histogramme empilé, « Quels mois concentrent les feux, et de quelle taille ? » : `Nb feux` par `Calendrier[Mois]`, empilé par `Incendies[Taille du feu]` (4 classes : moins de 0,1 ha, 0,1 à 1 ha, 1 à 10 ha, 10 ha ou plus)
- tableau, « Des petits ou des grands feux : d'où vient la surface brûlée ? » : par taille, les feux, leur part, la surface et sa part. La plupart des feux sont petits, mais la surface vient des 33 feux de 10 ha ou plus
- histogramme, « Part des jours avec un feu, selon le niveau de danger FWI » : `Part des jours avec feu` par `JoursFWI[Niveau de danger]`
- tableau du détail par niveau : seuil de FWI, jours, jours avec feu, part des jours avec feu, part des feux
- les 4 niveaux viennent du FWI, pas du bulletin : la Météo des forêts n'a jamais été « très élevé » dans le Grand Est en 2024-2025, et ne couvre que juin à septembre. Seuils : faible sous 11,2, modéré de 11,2 à 23,0, élevé de 23,0 à 38, très élevé à partir de 38 (décidés le 09/12, fiche dans `kpi/02_fiches_indicateurs.md`, partie Lawson)

### Page 5 · France

Titre : **Le Grand Est et le Bas-Rhin face au reste de la France**

- segments : année (SIS), saison du bulletin, zone (Grand Est ou reste de la France)
- 4 cartes : `Année record, France` (2009), `Année record, Grand Est` (2015), `Rang du Bas-Rhin` (20e sur 97 départements), `Bas-Rhin contre la médiane` (59 j / 104 j au niveau « modéré » ou plus)
- carte choroplèthe, « Où partent les feux de végétation ? (par région) » : `Feux de végétation (France)` par `DepartementsFrance[Lieu]`, en dégradé de vert
- histogramme, « En quelle année le Grand Est a-t-il eu le plus de feux de végétation ? » : `Feux de végétation, Grand Est` par `SISFrance[Année]`
- carte choroplèthe, « Où le bulletin est-il le plus souvent « modéré » ou plus ? (par région) » : `Part des jours modéré ou plus` par `DepartementsFrance[Lieu]`. Une part et non un nombre de jours, pour comparer des régions qui n'ont pas le même nombre de départements
- histogramme groupé, « Le bulletin est-il plus souvent haut ailleurs ? (part des jours) » : `Part des jours faible`, `modéré`, `élevé` et `très élevé` par `DepartementsFrance[Région]`. Les 4 niveaux sont toujours affichés : un niveau jamais atteint vaut 0,0 % au lieu de disparaître. Grand Est 79,1 / 17,6 / 3,3 / 0,1 %, reste de la France 65,8 / 25,9 / 7,8 / 0,4 %
- les cartes sont cadrées sur la métropole (zoom fixe) ; les boutons + et − permettent de zoomer sur une région

### Page 6 · Réponses 2027

Titre : **Nos réponses pour la saison 2027**

- la page reprend les réponses de `docs/reponse-sdis.md` (version du 09/12/2026) : c'est la conclusion du tableau de bord, à lire après les pages de chiffres
- une carte par recommandation, de la plus simple à lancer à la plus lourde, avec un grand chiffre et une ligne d'explication (l'effort et l'impact se présentent à l'oral) :
  1. saisir la cause : 13 % des feux ont une cause saisie (97 sur 735)
  2. la prévention, sur les travaux puis les particuliers : 90 % de la surface brûlée de cause connue (568 ha sur 629 viennent des causes involontaires)
  3. les communes régulières : 27 % des départs 2024-2025 du Bas-Rhin (3 sur 11), à Haguenau, Plaine, Niederbronn, Mertzwiller et Kutzenhausen
  4. le renfort sur le FWI : 97 départs couverts sur 614 en 131 jours (2017-2025), seuil recalé chaque hiver (20,4 en 2025)
- en bas : le calendrier en 3 étapes (cet hiver, avant le 1er mars 2027, de mars à octobre 2027), la saison 2026 (FWI moyen de 14,5, 50 jours au-dessus du seuil) et ce qu'il nous faut du SDIS (coût d'une journée, budget 2027, seuil actuel, interventions 2026)
- ce sont des zones de texte, pas des mesures : si `docs/reponse-sdis.md` change, mettre la page à jour à la main

### Page 7 · Annexe

Titre : **Combien de feux dans cette commune, cette année-là ?** (pour vérifier un cas)

- tableau : `Communes[Commune]`, `Departements[Département]`, `Calendrier[Année]`, `Nb feux`, `Surface brûlée (ha)`, `Nb feux de 1 ha ou plus`
- segments : année, département. Pas de segment de cause sur cette page (règle sur les données personnelles)

### Disposition mobile

Affichage > Disposition mobile, page Contexte : les 4 cartes en haut, puis l'histogramme par année et les barres par département.

## 5. Vérifier ses chiffres

Sans aucun filtre, le rapport doit afficher :

| Mesure | Grand Est | Bas-Rhin (67) |
|---|---|---|
| Nb feux | 735 | 83 |
| Surface brûlée (ha) | 1 579,9 | 49,2 |
| Surface moyenne (ha) | 2,15 | 0,59 |
| Nb feux de 1 ha ou plus | 204 | 22 |
| Part cause connue | 13,2 % | 15,7 % |
| Part hors juin-septembre | 43,5 % | 51,8 % |
| Années renseignées | 19 | 8 |
| Nb causes connues | 97 | 13 |
| Part involontaire (causes connues) | 59,8 % | vide (moins de 20 causes connues) |

Page Quand, seuil « 2 - modéré » :

| Mesure | Grand Est | Bas-Rhin (67) |
|---|---|---|
| Feux pendant la publication | 46 | 8 |
| Feux couverts | 9 | 3 |
| Taux couverts (Météo des forêts) | 19,6 % | 37,5 % |
| Jours de renfort | 69 | 5 |
| Jours de renfort avec feu | 7 | 2 |
| Précision | 10,1 % | 40,0 % |

Seuil « 3 - élevé », Grand Est : 1 feu couvert sur 46, 2 jours de renfort. Part dans les secteurs prioritaires, Bas-Rhin, années 2024 et 2025 : 27 % (3 feux sur 11), comme dans la fiche de Firas.

Carte d'évolution, sans année choisie : « Évolution 2025 / 2024 », +260 % (5 départements renseignés les deux années, 10 feux puis 36).

Page Quand, règle recommandée (les mêmes chiffres que `python -m src.q4`, budget de 20 jours, Grand Est, 2017-2025) :

| Règle | Départs couverts | Jours de renfort | Jours au plus en une saison | Saisons au-dessus de 20 jours |
|---|---|---|---|---|
| seuil fixe | 312 sur 614 | 396 | 90 | 7 |
| seuil recalé chaque saison | 254 | 286 | 75 | 6 |
| seuil fixe avec plafond | 78 | 147 | 20 | 0 |
| seuil recalé avec plafond (recommandée) | 97 (15,8 %) | 131 | 20 | 0 |

Page Détails, sans filtre (Grand Est) :

| Taille du feu | Feux | Surface (ha) | Part de la surface |
|---|---|---|---|
| moins de 0,1 ha | 433 | 5,4 | 0,3 % |
| 0,1 à 1 ha | 98 | 29,4 | 1,9 % |
| 1 à 10 ha | 171 | 398,6 | 25,2 % |
| 10 ha ou plus | 33 | 1 146,5 | 72,6 % |

| Niveau de danger (FWI, 2006-2025) | Jours | Jours avec feu | Part des jours avec feu | Part des feux |
|---|---|---|---|---|
| 1 - faible (< 11,2) | 27 220 | 303 | 1,1 % | 46,4 % |
| 2 - modéré (11,2 à 23) | 3 027 | 196 | 6,5 % | 30,2 % |
| 3 - élevé (23 à 38) | 1 035 | 100 | 9,7 % | 16,6 % |
| 4 - très élevé (≥ 38) | 131 | 35 | 26,7 % | 6,8 % |

Mois le plus touché : juillet (177 feux), puis août (139) et avril (137).

Page France, sans filtre :

| Mesure | Valeur |
|---|---|
| Année record, France (feux de végétation des SIS) | 2009 (67 501) |
| Année record, Grand Est | 2015 (6 512) |
| Rang du Bas-Rhin, 2008-2024 | 20e sur 97 départements |
| Jours « modéré » ou plus, juin-septembre 2024-2026 | Bas-Rhin 59, département médian 104 |
| Bulletin « faible » / « modéré » | Grand Est 79,1 % / 17,6 % ; reste de la France 65,8 % / 25,9 % |

Sur la carte des feux, le Grand Est est la 4e région (53 671 feux de végétation), derrière l'Occitanie, PACA et Auvergne-Rhône-Alpes. Sur celle du bulletin, il est 9e sur 13 (20,9 % des jours au moins « modéré »), loin de la Corse (81,2 %) et de PACA (68,7 %).

La table `SeuilFWI` et les mesures « (FWI) » restent dans le modèle (elles donnent encore les chiffres de `python -m src.h3`), mais n'ont plus de page : la règle recommandée les remplace.

Si un chiffre ne colle pas : vérifier d'abord les relations (page 17 du guide), puis le type des colonnes de date et de code.

## 6. Limites

- les jours de renfort sont comptés en jours x département
- le 67 n'a que 8 feux pendant la publication de la Météo des forêts : ses taux se jouent à un feu près
- les jours de renfort FWI sont comptés en jours (un seul seuil pour la région), et ceux de la Météo des forêts en jours x département : les deux ne s'additionnent pas
- la règle recommandée (page Quand) est lue telle que `python -m src.q4` l'a calculée : Power BI ne la recalcule pas. Pour la mettre à jour, relancer `python -m src.q4`, puis actualiser
- le FWI de Copernicus s'arrête au 31/08/2026 : Copernicus a cessé de mettre ce jeu de données à jour le 16/11/2026 (message du serveur au téléchargement du 06/12/2026). Les jours de septembre et d'octobre 2026 ne sont donc pas comptés
- 2026 n'a pas encore de feux : le site de la BDIFF indique que « les années en cours de saisie ne sont pas diffusées » (vérifié le 06/12/2026). 2026 sortira en 2027. Ce qui couvre 2026 : la Météo des forêts (juin à septembre, mesure `Jours au-dessus du seuil 2024-2026`) et le FWI (jusqu'en août, mesures « (FWI) »). Les interventions 2026 du SDIS sont demandées dans #41
- `Taux couverts (Météo des forêts)` n'est pas le taux de départs couverts de la fiche indicateur (`kpi/02`, #75) : ici c'est la Météo des forêts, juin à septembre 2024-2025 (20 %) ; dans la fiche, c'est le FWI, toute l'année : la règle recommandée de la page Quand (15,8 % sur 2017-2025)
- `Évolution vs N-1` ne compare que les départements renseignés les deux années (règle P1). Elle est vide si aucun ne l'est
- Power Query ne nettoie plus rien : il lit l'étoile du pipeline, qui applique les règles (B3, B9, P1). Deux calculs restent dans Power Query : le FWI moyen du Grand Est (le même que `fwi_grand_est` dans `src/h3/regle.py` : les jours de renfort de la partie 5 retombent exactement) et le niveau de la Météo des forêts du jour de chaque feu
- page France : la BSPP (Paris et petite couronne) et le BMPM (Marseille) n'ont pas de code département dans les statistiques des SIS. Leurs feux comptent dans le total France, pas dans le rang du Bas-Rhin ni sur la carte
- page France : les cartes sont dessinées par région. Avec les noms de départements, la carte n'en reconnaissait qu'environ la moitié (le Bas-Rhin et la Moselle manquaient). L'outre-mer n'est pas sur les cartes, mais reste dans les chiffres
- le fichier `.pbix` contient les données (commune, date, cause) : il ne va pas sur GitHub, comme `data/`
