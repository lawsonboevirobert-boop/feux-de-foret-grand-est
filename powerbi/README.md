# Tableau de bord Power BI (UE01.C)

Le tableau de bord du SDIS 67, en projet Power BI (`.pbip`) : le modèle, les requêtes, les mesures et les 6 pages sont en fichiers texte, lisibles et relus dans git comme le reste du dépôt.

Power BI lit le modèle en étoile du pipeline (`data/processed/etoile/`, #76) : les règles de nettoyage ne sont écrites qu'à un seul endroit, dans `src/`. Seul le nom des communes vient encore du COG brut, pour l'affichage.

| Fichier | Contenu |
|---|---|
| `projet/TableauDeBord-SDIS67.pbip` | **le projet à ouvrir dans Power BI Desktop** |
| `projet/TableauDeBord-SDIS67.SemanticModel/` | le modèle : tables, colonnes, mesures, relations, requêtes Power Query (format TMDL) |
| `projet/TableauDeBord-SDIS67.Report/` | le rapport : l'accueil, les 5 pages numérotées et leurs visuels (format PBIR) |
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

Le modèle : deux tables de faits et quatre dimensions, plus deux tables de paramètre reliées à rien.

| Table Power BI | Table de l'étoile | Une ligne = |
|---|---|---|
| Incendies (faits) | `fait_feu`, plus le niveau de la Météo des forêts du jour | un feu (735) |
| MeteoForets (faits) | `fait_jour_departement`, les jours où le bulletin est publié | un jour x un département, juin à septembre depuis 2024 |
| Calendrier | `dim_date`, plus le FWI moyen du Grand Est du jour | un jour, 2006-2026 |
| Departements | `dim_departement` | un des 10 départements |
| Communes | `dim_commune`, plus le nom du COG | une des 5 115 communes |
| Causes | `dim_cause` | une cause (« Non renseignée » quand elle est vide) |
| InterventionsSIS (faits) | `data/processed/interventions_sis.csv` (pas dans l'étoile), Grand Est | un département et une année, 2008-2024 |
| Seuil | (paramètre) | un niveau de la Météo des forêts, pour la page Décision |
| SeuilFWI | (paramètre) | un seuil de FWI, pour la page FWI |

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
   - renommer la requête (volet de gauche) avec le nom du fichier sans le numéro : `DossierProjet`, `LireEtoile`, `JoursDepartement`, `Incendies`, `MeteoForets`, `Communes`, `Departements`, `Causes`, `Seuil`, `Calendrier`, `SeuilFWI`, `InterventionsSIS`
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
| `Communes[Code commune]` | `Incendies[Code commune]` |
| `Causes[Cause]` | `Incendies[Cause]` |
| `Departements[Code département]` | `InterventionsSIS[Code département]` |

Ne pas relier `Communes` à `Departements`, ni `Seuil` ou `SeuilFWI` à quoi que ce soit. Power BI crée parfois des relations tout seul : supprimer celles qui ne sont pas dans le tableau.

4. `Departements[Lieu]` : Outils de colonne > Catégorie de données > Département (ou Lieu). `Seuil[Niveau de déclenchement]` : Trier par colonne > `Niveau`.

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

- deux encadrés, « Quand lancer le renfort » et « Où placer les moyens fixes » : les recommandations de la réponse au SDIS (#105)
- 4 chiffres : 62 jours de renfort sur 69 sans aucun feu au niveau « modéré » ; 23 départs sur 123 couverts en 19 jours avec le seuil de FWI de 23,0 (2023-2025) ; 27,3 % des départs 2024-2025 du Bas-Rhin dans les 10 secteurs prioritaires ; 8,3 % de la surface du département. Ces mesures sont fixées sur leur périmètre (mesures « Accueil : … »)
- deux encadrés, « Contre quoi faire de la prévention » et « Ce qu'il faut pour chiffrer en euros »
- 5 boutons vers les pages numérotées

### Page 1 · Synthèse (Où en est-on ?)

Titre : **735 feux saisis dans le Grand Est depuis 2006, dont la moitié dans les Vosges**

- segments : `Calendrier[Année]`, `Departements[Département]`, `Causes[Cause]`
- 4 cartes : `Nb feux`, `Évolution vs N-1` (titre tiré de la mesure `Titre évolution` : « Évolution 2025 / 2024 » sans année choisie), `Surface brûlée (ha)`, `Part hors juin-septembre`
- histogramme du haut : `Feux de végétation (SIS)` par `InterventionsSIS[Année]`, la série qui se compare d'une année à l'autre (2008-2009 et 2014-2024)
- histogramme du bas : `Nb feux` (BDIFF) par `Calendrier[Année]`, avec `Départements renseignés` en infobulle : la hauteur des barres dépend aussi de la saisie (2 départements en 2018, 10 en 2025). Pas de second axe : deux échelles sur un même graphique trompent la lecture
- barres horizontales triées : `Nb feux` par `Departements[Département]`

### Page 2 · Analyse (Pourquoi ?)

Titre : **43 % des feux partent hors de juin à septembre, quand la Météo des forêts n'est pas publiée**

- segments : année, département
- histogramme : `Nb feux` par `Calendrier[Mois]` (mars et avril : beaucoup de feux, pas encore de bulletin)
- barres : `Feux un jour de bulletin` par `Incendies[Niveau du jour]` : seulement les feux partis un jour de bulletin (37 faible, 8 modéré, 1 élevé), sinon les 689 feux sans bulletin écrasent le graphique
- barres triées : `Nb feux` par `Causes[Cause]`, avec la carte `Part cause connue` à côté (13 %)
- ne jamais mettre la cause dans un visuel par commune

### Page 3 · Décision (Que fait-on ?)

Titre : **Au niveau « modéré », 9 jours de renfort sur 10 n'ont eu aucun feu**

- segment : `Seuil[Niveau de déclenchement]` en sélection unique, plus le département
- 4 cartes : `Jours de renfort`, `Taux couverts (Météo des forêts)`, `Précision`, `Jours de renfort sans feu`
- tableau par `Departements[Département]` : `Jours de renfort`, `Feux pendant la publication`, `Feux couverts`, `Taux couverts (Météo des forêts)`, `Précision`, et `Jours au-dessus du seuil 2024-2026` (« Jours, avec 2026 », juin à septembre) : la seule colonne qui montre les bulletins de 2026
- carte : `Secteurs prioritaires 67, 2024-2025` (27,3 %, toujours sur le Bas-Rhin et 2024-2025, quels que soient les segments) + tableau des communes du Bas-Rhin : `Communes[Commune]`, `Secteur 2020-2023` (classés sur 2020-2023, mesurés en 2024-2025), `Dans la liste 2027` (la liste de la réponse au SDIS), `Feux saisis dans le Bas-Rhin`

### Page 4 · Seuil FWI

Titre : **Un seuil de FWI fixe donne trop de jours de renfort les étés chauds, et aucun les étés humides**

- segments : `SeuilFWI[Seuil de FWI]` en sélection unique (sans choix : 23,0), année, département
- 4 cartes : `Jours de renfort (FWI)`, `Départs couverts (FWI)`, `Taux couverts (FWI)`, `Précision (FWI)`
- histogramme : `Jours de renfort (FWI)` par `Calendrier[Année]`, à comparer au budget supposé de 20 jours par saison
- barres : `Nb feux` et `Départs couverts (FWI)` par département
- les 3 seuils : 14,1 (seuil fixe calé sur 2006-2016, Q4), 20,4 (seuil de la saison 2025 recalé sur 2014-2024, Q4), 23,0 (valeur de départ du KPI, calé sur 2017-2022, H3)

### Page 5 · Détail

Titre : **Le détail par commune et par année, pour vérifier un cas**

- tableau : `Communes[Commune]`, `Departements[Département]`, `Calendrier[Année]`, `Nb feux`, `Surface brûlée (ha)`, `Nb feux de 1 ha ou plus`
- segments : année, département. Pas de segment de cause sur cette page (règle sur les données personnelles)

### Disposition mobile

Affichage > Disposition mobile, page Synthèse : les 4 cartes en haut, puis l'histogramme par année et les barres par département.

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

Page Décision, seuil « 2 - modéré » :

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

Page FWI, Grand Est (les mêmes chiffres que `python -m src.h3` et `python -m src.q4`) :

| Seuil | Années | Jours de renfort | Départs couverts | Précision |
|---|---|---|---|---|
| 23,0 | 2023 à 2025 | 19 (14, 0 et 5) | 23 sur 123 (18,7 %) ; 2 sur 13 dans le Bas-Rhin | 74 % (14 sur 19) |
| 23,0 | 2017 à 2022 | 4, 24, 26, 40, 0 et 25 | | |
| 14,1 | 2017 à 2025 | 396 | 312 sur 614 | |
| 20,4 | 2025 | 11 | 11 sur 58 | |

Une année renseignée sans départ couvert affiche 0 (2007) ; une année sans aucun feu saisi reste vide (2009).

Si un chiffre ne colle pas : vérifier d'abord les relations (page 17 du guide), puis le type des colonnes de date et de code.

## 6. Limites

- les jours de renfort sont comptés en jours x département
- le 67 n'a que 8 feux pendant la publication de la Météo des forêts : ses taux se jouent à un feu près
- les jours de renfort FWI sont comptés en jours (un seul seuil pour la région), et ceux de la Météo des forêts en jours x département : les deux ne s'additionnent pas
- la page FWI applique un seuil fixe. La règle recommandée pour Q4 (seuil recalé chaque hiver, plafond de 20 jours) n'y est pas : ses résultats sont dans `docs/analyse/budget-jours-q4.md`
- le FWI de Copernicus s'arrête au 31/08/2026 : Copernicus a cessé de mettre ce jeu de données à jour le 16/11/2026 (message du serveur au téléchargement du 06/12/2026). Les jours de septembre et d'octobre 2026 ne sont donc pas comptés
- 2026 n'a pas encore de feux : le site de la BDIFF indique que « les années en cours de saisie ne sont pas diffusées » (vérifié le 06/12/2026). 2026 sortira en 2027. Ce qui couvre 2026 : la Météo des forêts (juin à septembre, colonne « Jours, avec 2026 » de la page Décision) et le FWI (jusqu'en août, page FWI). Les interventions 2026 du SDIS sont demandées dans #41
- `Taux couverts (Météo des forêts)` n'est pas le taux de départs couverts de la fiche indicateur (`kpi/02`, #75) : ici c'est la Météo des forêts, juin à septembre 2024-2025 (20 %) ; dans la fiche, c'est le FWI, toute l'année, test 2023-2025 (19 %), sur la page FWI
- `Évolution vs N-1` ne compare que les départements renseignés les deux années (règle P1). Elle est vide si aucun ne l'est
- Power Query ne nettoie plus rien : il lit l'étoile du pipeline, qui applique les règles (B3, B9, P1). Deux calculs restent dans Power Query : le FWI moyen du Grand Est (le même que `fwi_grand_est` dans `src/h3/regle.py` : les jours de renfort de la partie 5 retombent exactement) et le niveau de la Météo des forêts du jour de chaque feu
- le fichier `.pbix` contient les données (commune, date, cause) : il ne va pas sur GitHub, comme `data/`
