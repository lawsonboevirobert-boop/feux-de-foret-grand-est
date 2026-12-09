# Classement des objectifs (UE01.B, séance 4)

Les 4 objectifs retenus en séance 1 ([diagnostic et objectifs](01_diagnostic_objectifs.md), partie 3), classés pour dire au SDIS 67 lequel mener en premier. Proposé par Lawson, relu par Franck le 09/12 (#146).

La méthode suit la consigne :

1. les objectifs dont la donnée manque sont reportés ou éliminés d'abord ;
2. on classe les autres en lisant l'impact et le coût ensemble, dans une matrice. On ne divise jamais l'un par l'autre ;
3. pour chaque objectif qui n'est pas en tête : ce qu'on abandonne ou reporte, pourquoi, et ce que ça coûte.

Termes : [glossaire](glossaire.md). Les choix sont aussi dans le [journal des décisions](decisions.md) (08/12).

## 1. Ce qu'on appelle impact et coût

- **Impact** : ce que l'objectif change pour une décision du SDIS, lu sur son indicateur. On dit s'il est établi (mesuré sur nos données) ou supposé
  - **fort** : il répond à la question centrale de la commande, avec un effet mesuré qui bat le hasard, marge comprise
  - **moyen** : il oriente une décision, mais son effet sur les feux n'est qu'une hypothèse
  - **nul** : l'action testée ne fait pas mieux que ce qui existe
- **Coût** : ce que l'objectif ajoute par rapport à ne rien changer (la baseline). Ce que le SDIS paie déjà n'entre pas
  - **faible** : pas de moyens en plus, seulement du calcul et du suivi
  - **non chiffré** : demande des moyens nouveaux dont aucune source ne donne le prix

## 2. D'abord, la donnée manque-t-elle ?

| # | Objectif (résumé) | Question | La donnée | Suite |
|---|---|---|---|---|
| 1 | règle de déclenchement : le FWI seul, seuil recalé chaque hiver, plafond de 20 jours ; au moins 11 % des départs couverts en 2026 | Q3, Q4 | complète : FWI de 2006 à août 2026 sans trou, 614 départs jugés sur 9 saisons | classé |
| 2 | seuil propre au 67, s'il couvre au moins 20 % de départs en plus que le seuil régional | Q5 | complète : 63 départs du 67 sur 2017-2025, avec la marge | classé |
| 3 | les communes régulières du 67 reçoivent au moins 27 % des départs en 2026 et 2027 | Q1 | **manque** : 11 départs pour la valeur de départ (marge de 0 % à 50 %), bruit non estimable, et les saisons mesurées ne seront publiées qu'en 2027 et 2028 | **reporté** avant le classement |
| 4 | la cause involontaire reste au-dessus de 50 % des causes connues | Q2 | **partielle** : 97 causes connues sur 735 départs (13,2 %), et la saisie des causes change (41,4 % de causes renseignées en 2025, une alerte du bruit) | classé, avec cette réserve |

## 3. La matrice impact × coût

| | Coût faible | Coût non chiffré |
|---|---|---|
| **Impact fort** | **1** (Q3, Q4) | |
| **Impact moyen, supposé** | | **4** (Q2) |
| **Impact nul** | **2** (Q5) | |

Le détail de chaque case :

- **Objectif 1 (Q3, Q4)**
  - **impact fort, établi pour le choix des jours.** Sur 9 saisons, la règle couvre 97 départs sur 614 (15,8 %, marge de 11,1 % à 20,8 %), avec 131 jours de renfort. Le même nombre de jours tirés au hasard en couvrirait environ 36, soit 61 de moins. La conclusion tient dans 8 variantes de calcul sur 8 ([fiche de Lawson](02_fiches_indicateurs.md), RACER, « Robust »). Dans le 67 seul : 19 départs sur 63 (30 %)
  - **réserve écrite :** couvrir un départ ne veut pas dire l'éteindre plus tôt. L'effet du renfort sur les feux reste une **hypothèse**, à attribuer avec la partie B du [plan d'attribution](03_attribution.md)
  - **coût faible :** le nombre de jours ne change pas (20 par saison, supposé, #41), seuls les jours choisis changent. Ce qui s'ajoute : recaler le seuil chaque hiver (un calcul sur des sources publiques, le script existe) et suivre le KPI une fois par an
- **Objectif 4 (Q2)**
  - **impact moyen, supposé.** Le levier est établi sur les causes connues : la cause involontaire est en tête partout où on a assez de causes, entre 57 % et 63 % selon le sous-ensemble. Mais rien ne dit de combien une campagne de prévention ferait baisser les départs : le bénéfice n'est qu'une **hypothèse**
  - **coût non chiffré :** une campagne de prévention vers les travaux et les particuliers demande des moyens nouveaux (temps d'agents, supports). Aucune source publique n'en donne le coût
- **Objectif 2 (Q5)**
  - **impact nul, établi :** le seuil propre au 67 couvre 10 % de départs en moins que le seuil régional (marge de −21 % à −2 %), et aucun des 10 000 tirages n'atteint les +20 % visés
  - **coût faible :** le même calcul qu'un seuil régional

## 4. Le classement

| Rang | Objectif | Question | Impact | Coût | Suite |
|---|---|---|---|---|---|
| **1** | règle de déclenchement de Q4 | Q3, Q4 | fort (choix des jours établi ; effet sur les feux supposé) | faible | **mené en premier**, objet du dossier de ROI |
| 2 | prévention ciblée sur la cause involontaire | Q2 | moyen, supposé | non chiffré | **reporté** |
| 3 | moyens fixes dans les communes régulières | Q1 | non mesurable aujourd'hui | non chiffré | **reporté** (donnée manquante) |
| 4 | seuil propre au 67 | Q5 | nul | faible | **abandonné** |

L'objectif 1 passe en tête parce qu'il est le seul dont l'impact est mesuré et le coût faible. C'est aussi la question centrale de la commande : à partir de quand lancer le dispositif renforcé.

## 5. Ce qu'on abandonne ou reporte, et ce que ça coûte

**Rang 2, objectif 4 (Q2) : reporté**

- **Ce qu'on reporte :** on ne recommande pas, pour 2027, de déplacer du budget vers une campagne de prévention sur les causes involontaires
- **Pourquoi :**
  - le chiffre repose sur 13,2 % des départs ;
  - la borne basse de sa marge passe juste sous 50 % (49,5 %) ;
  - la saisie des causes change d'une année à l'autre (alerte de 2025).
  
  Un chiffre qui bouge avec la saisie ne doit pas décider d'un budget
- **Ce que ça coûte :** si le levier est réel, une saison de plus sans prévention ciblée, donc des départs involontaires qu'on aurait pu éviter. On ne sait pas combien : c'est justement le bénéfice qu'on ne sait pas chiffrer. Le SDIS garde sa prévention actuelle
- **Ce qui le débloquerait :**
  - les causes de 2026 dans la BDIFF, pour voir si la saisie se stabilise ;
  - les causes connues du SDIS 67 lui-même (à demander, #41).

**Rang 3, objectif 3 (Q1) : reporté**

- **Ce qu'on reporte :** placer pour 2027 des moyens fixes (guet, patrouilles prépositionnées) sur les communes de notre liste (les communes régulières depuis le 09/12)
- **Pourquoi :**
  - 11 départs seulement pour la valeur de départ, avec une marge de 0 % à 50 % ;
  - le bruit n'est pas estimable ;
  - l'objectif se mesure sur 2026 et 2027, que la BDIFF publiera en 2027 et 2028.
- **Ce que ça coûte :**
  - le SDIS garde son placement actuel. Si la concentration est réelle (27 % des départs sur 8,3 % du département, mesurée sur 11 départs), il manque l'occasion de mettre ses moyens fixes au bon endroit ;
  - on attend : la réponse n'arrive pas avant 2028.
- **Ce qui l'accélérerait :** les interventions du SDIS 67 pour feux de végétation, commune par commune, qui ont des centaines de feux par an au lieu de quelques-uns (à demander, #41)

**Rang 4, objectif 2 (Q5) : abandonné**

- **Ce qu'on abandonne :** caler un seuil propre au Bas-Rhin. L'objectif, lui, a sa réponse : le seuil régional suffit, et il est repris dans l'objectif 1
- **Pourquoi :** le seuil propre fait moins bien que le seuil régional, et aucun tirage n'atteint le gain visé
- **Ce que ça coûte :**
  - presque rien. Une seule règle pour le Grand Est est même plus simple à tenir ;
  - on perd une règle propre au 67 si son climat s'écartait un jour de celui du Grand Est. Les jours de renfort du 67 sous chaque seuil restent suivis (garde-fou de la fiche de Franck) : on refera la comparaison s'ils divergent.

## 6. Ce qui suit

L'objectif 1 fait l'objet du [dossier de ROI](05_roi.md). Mené en premier ne veut pas dire rentable : son ROI central est négatif les étés ordinaires (−0,38), et ne devient positif que si un été sur 50 ressemble à 2026. Le classement porte sur l'impact mesuré, le choix des jours, pas sur les jours économisés. Son plan d'attribution (partie B) dit quel écart, sur quel indicateur, confirmerait le bénéfice.

