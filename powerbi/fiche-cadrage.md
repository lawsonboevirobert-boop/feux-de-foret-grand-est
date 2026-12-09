# Fiche de cadrage du tableau de bord (UE01.C)

Binôme : Lawson Robert et Denis Wilson-Bahun  Date : 20/11/2026, mise à jour le 08/12/2026

| | |
|---|---|
| **Le décideur** | la direction du SDIS 67 (pompiers du Bas-Rhin) |
| **La décision** | avant la saison 2027 (mars) : où concentrer les moyens contre les départs de feu, et à partir de quel niveau de la Météo des forêts lancer le dispositif renforcé (patrouilles, guet), avec un budget qui limite le nombre de jours |
| **Problématique 1 · Où** | Pour la saison des feux 2027 (mars à octobre), sur quelles communes du Bas-Rhin et sur quelles causes de feu le SDIS 67 doit-il concentrer ses moyens humains et financiers, en décidant avant le 1er mars 2027 ? |
| **Problématique 2 · Quand** | Pour la saison des feux 2027 (mars à octobre), à partir de quel niveau de danger le SDIS 67 doit-il lancer le dispositif renforcé pour couvrir le plus de départs de feu sans dépasser son budget de jours par saison, en fixant la règle avant le 1er mars 2027 ? |
| **Question 1 · Où en est-on ?** | combien de feux, quelle surface, où et quelles années, dans le Bas-Rhin comparé au reste du Grand Est |
| **Question 2 · Pourquoi ?** | quand partent les feux (mois, saison, niveau de danger du jour), et pour quelles causes, quand elles sont connues |
| **Question 3 · Que fait-on ?** | quel niveau de déclenchement couvre le plus de feux pour le moins de jours sans feu ; quelles communes du 67 surveiller en priorité |

## Les pages, une question par titre (à faire dans le rapport)

Chaque page porte une question en titre et sa réponse juste en dessous. Chaque visuel répond à une question lui aussi.

| Page | Question (titre) | Réponse (sous-titre) |
|---|---|---|
| Accueil | Où concentrer les moyens, et quand lancer le renfort ? | les deux problématiques, avec la réponse de chacune |
| 1. Contexte | Où en est le Bas-Rhin par rapport au Grand Est ? | 83 feux saisis sur 735, et 12 années sur 20 sans aucune saisie |
| 2. Où | Où concentrer les moyens contre les départs de feu ? | tester 10 communes en 2027 ; prévention d'abord sur les travaux, puis sur les particuliers |
| 3. Quand | À partir de quel niveau de danger lancer le renfort ? | le FWI, avec un seuil recalé chaque hiver et un plafond de jours ; en repli, « modéré » avec un plafond (non testé) |
| 4. Détail | Combien de feux dans cette commune, cette année-là ? | annexe, pour vérifier un cas |

Les visuels des pages 2 et 3 :

| Page | Visuel | Question (titre du visuel) |
|---|---|---|
| Où | carte des 10 secteurs | Les 10 communes reçoivent quelle part des départs ? (27 %, soit 3 sur 11) |
| Où | tableau des communes du Bas-Rhin | Quelles communes surveiller en premier en 2027 ? |
| Où | feux par cause | Sur quelle cause mettre l'argent de la prévention ? |
| Où | cartes des causes connues | Sur combien de feux connaît-on la cause ? (97 sur 735, soit 13 %) |
| Quand | feux par mois | Combien de feux partent quand le bulletin n'est pas publié ? |
| Quand | feux par niveau du jour | Les feux partent-ils les jours annoncés dangereux ? |
| Quand | cartes du seuil de la Météo des forêts | Que donne le seuil choisi : combien de jours, combien de feux couverts ? |
| Quand | **à ajouter** : jours de renfort par saison, seuil fixe et règle recommandée | Quelle règle tient le budget de 20 jours ? |
| Quand | **à ajouter** : départs couverts et jours utilisés, les 4 règles | Parmi les règles qui tiennent le budget, laquelle couvre le plus de départs ? |

**La règle recommandée** (seuil de FWI recalé chaque hiver, plafond de 20 jours) n'est pas encore dans le rapport. Ses chiffres sont déjà dans le dépôt, il suffit de charger les deux fichiers :

- `docs/analyse/q4/jours-par-saison.csv` : filtrer `budget` = 20, une ligne par règle et par saison (`jours`, `departs`, `couverts`)
- `docs/analyse/q4/resultats.csv` : filtrer `budget` = 20 et `zone` = Grand Est, une ligne par règle

À retrouver pour « seuil recalé avec plafond » : 97 départs couverts sur 614, 131 jours de renfort, 20 jours au plus par saison. La cause ne doit jamais pouvoir être filtrée ni affichée par commune sur la page Où, qui a les deux : pas de segment de cause, et pas d'interaction entre le graphique des causes et le tableau des communes.

## Les indicateurs (KPI)

| KPI | Formule DAX (mesure) | Question | Visuel |
|---|---|---|---|
| Nombre de feux, comparé à N-1 | `Nb feux = COUNTROWS(Incendies)` ; `Évolution vs N-1 = DIVIDE([Nb feux] - [Nb feux N-1], [Nb feux N-1])` | 1 | carte KPI + histogramme par année |
| Surface brûlée (ha) | `Surface brûlée (ha) = SUM(Incendies[Surface (ha)])` | 1 | carte KPI + barres par département |
| Part des feux hors juin-septembre | `DIVIDE(CALCULATE([Nb feux], Calendrier[Période Météo des forêts] = "Hors publication"), [Nb feux])` | 2 | carte KPI + histogramme par mois |
| Taux couverts (Météo des forêts), avec les jours de renfort | `DIVIDE([Feux couverts], [Feux pendant la publication])` ; `Jours de renfort` | 3 | cartes KPI pilotées par le segment du seuil + tableau par département |
| Précision (garde-fou) | `DIVIDE([Jours de renfort avec feu], [Jours de renfort])` | 3 | carte KPI |
| Taux de départs couverts de la règle recommandée, avec les jours de renfort | à ajouter : `couverts` ÷ `departs` de `jours-par-saison.csv`, 15,8 % (97 sur 614) sur 2017-2025 | 3 | histogramme par saison + tableau des 4 règles |
| Part des feux dans les secteurs prioritaires du 67 | `DIVIDE(CALCULATE([Nb feux], Communes[Secteur prioritaire 67] = TRUE()), [Nb feux])` | 3 | carte KPI + tableau des communes |

Toutes les formules sont dans `mesures.dax`.

## Les sources de données

| Source | Ce qu'elle apporte | Colonne de liaison |
|---|---|---|
| BDIFF (Grand Est, 2006-2025) | les feux : date, commune, surface, cause | Code commune, Date, Code département, Cause |
| COG 2026 de l'INSEE | les communes et les départements, avec leurs noms | Code commune, Code département |
| Météo des forêts (2024-2026) | le niveau de danger de chaque jour, par département | Date + Code département |

## Ce que les données ne disent pas (à dire à l'oral)

- 2009 est vide partout, et le Bas-Rhin n'a que 8 années renseignées sur 20 : une année sans feu saisi est « non renseignée », pas « 0 feu »
- la cause n'est connue que pour 13 % des feux
- la Météo des forêts n'existe que depuis juin 2024, de juin à septembre : le seuil se juge sur 46 feux dans le Grand Est, dont 8 dans le 67
- les causes ne sont jamais croisées avec une commune (données personnelles, `docs/qualite/regles.md`)
