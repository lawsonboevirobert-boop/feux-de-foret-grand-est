# Plan d'attribution (UE01.B, séance 3)

**La recommandation :** à partir de la saison 2027, le SDIS 67 déclenche le dispositif renforcé avec la règle de Q4. C'est le FWI seul, avec un seuil recalé chaque hiver sur les 11 saisons précédentes et un plafond de 20 jours par saison.

Elle n'est pas appliquée. On vérifie ce qui peut l'être sur les données publiées, et on conçoit l'attribution du reste. Ce fichier est un plan, pas un résultat : aucune action n'a eu lieu.

La recommandation fait deux choses, et on les attribue séparément :

- **A. elle choisit les jours de renfort.** Ça se vérifie déjà sur l'historique, parce qu'on peut rejouer une règle sur les saisons passées ;
- **B. le renfort agit sur les feux de ces jours-là.** Ça ne se vérifie qu'une fois le dispositif lancé : personne n'a renforcé les jours simulés.

Termes : [glossaire](glossaire.md). Choix (point de comparaison, critère, période) : [journal des décisions](decisions.md), 08/12. Calculs : `python -m src.attribution` et `python -m src.bruit`, résultats dans [`docs/analyse/attribution/`](../docs/analyse/attribution/) et [`docs/analyse/bruit/`](../docs/analyse/bruit/).

## 1. Ce qu'on veut attribuer

| | A. Le choix des jours | B. L'effet du renfort sur les feux |
|---|---|---|
| **Action évaluée** | remplacer la pratique actuelle (un niveau de la Météo des forêts, valeur non publiée, #41) par la règle de Q4 | lancer patrouilles et guet les jours de renfort de la règle |
| **Indicateur suivi** | taux de départs couverts à 20 jours de renfort par saison (KPI principal, [fiche de Lawson](02_fiches_indicateurs.md)) | part des départs des jours de renfort qui atteignent 1 ha, dans le 67 |
| **Variation attendue** | plus de départs couverts que la pratique actuelle, au même nombre de jours | une baisse : un feu repéré plus tôt s'étend moins. Aucune source ne chiffre l'effet d'une patrouille : on ne fixe que le sens (supposé) |
| **Référence** | celle du KPI principal : la dernière saison lisible. Sur les saisons cumulées, la valeur de la règle avant toute action. Les deux sont dans la [fiche de Lawson](02_fiches_indicateurs.md#référence-bruit-et-seuil-dalerte-q3-q4-séance-3) | avant toute action, 16 % dans le 67 (3 départs sur 19, marge 0 % à 38 %) et 22 % dans le Grand Est (21 sur 97, marge 14 % à 30 %), 2017-2025 |
| **Bruit** | celui du KPI principal, dans la même [fiche](02_fiches_indicateurs.md#référence-bruit-et-seuil-dalerte-q3-q4-séance-3) | non estimable : aucune saison n'a 20 départs les jours de renfort dans le 67 |

Le bruit et les seuils d'alerte des autres indicateurs sont dans le [tableau du jeu](02_fiches_indicateurs.md#référence-bruit-et-seuil-dalerte-de-chaque-indicateur-séance-3).

## 2. Les explications possibles d'une variation

Une corrélation dans le temps ne dit pas pourquoi l'indicateur bouge. Pour chaque variation, trois explications sont à départager.

### A. Le taux de départs couverts monte

| Explication | Ce qu'on observerait si elle était vraie | Comment la vérifier |
|---|---|---|
| **la règle choisit mieux les jours** | sur les mêmes départs et la même saison, la règle de Q4 couvre plus de départs que la pratique actuelle, au même nombre de jours | rejouer les deux règles sur la même saison et compter l'écart (règle de lecture A) |
| **autre chose a changé : l'été ou le budget** | un été plus chaud ou plus de jours payés font monter le taux de **toutes** les règles. Exemple : 0 % en 2021, sans aucun jour de renfort, puis 24,7 % en 2022 | comparer les règles sur la même saison, ce qui retire l'été ; vérifier le garde-fou des jours de renfort et le gain sur le hasard |
| **pas un vrai changement : saisie ou hasard** | plus de départements saisis dans la BDIFF, ou un nombre de départs qui dépasse son seuil d'alerte ; un écart qui reste dans la marge d'erreur | les garde-fous du nombre de départs et des départements renseignés ; la marge de l'écart (bootstrap par jour) |

### B. La part des départs de 1 ha ou plus baisse les jours de renfort

| Explication | Ce qu'on observerait si elle était vraie | Comment la vérifier |
|---|---|---|
| **le renfort limite les feux** | la part baisse les jours de renfort, et pas les jours de comparaison des mêmes saisons, alors qu'avant l'action les deux étaient au même niveau | l'écart entre jours de renfort et jours de comparaison, avant et après (règle de lecture B) |
| **autre chose a changé** | une politique qui touche tous les jours (arrêté préfectoral d'interdiction, débroussaillement), un été plus humide, plus de moyens au SDIS en général : la part baisse aussi les jours de comparaison, ou dans le 68 | la même différence les jours de comparaison et dans le 68 ; les arrêtés de la préfecture du Bas-Rhin (à collecter) |
| **pas un vrai changement** | le hasard (peu de départs) ; ou un **effet de détection** : les patrouilles repèrent de petits feux qui n'auraient jamais été saisis, ce qui fait baisser la part de 1 ha ou plus sans qu'aucun feu ne soit plus petit | la marge de l'écart ; le nombre de départs par jour de renfort et la part des feux sous 0,1 ha. S'ils montent au-delà du bruit, c'est la détection |

## 3. Le point de comparaison

### A. La pratique actuelle, sur les mêmes départs

- **Ce qu'on compare :** la règle de Q4 et la pratique actuelle, rejouées sur la même saison, les mêmes départs, au même nombre de jours de renfort
- **Pourquoi c'est comparable :** même météo, même saisie, mêmes feux. Seule la règle change
- **Ce qui l'empêche de l'être parfaitement :** on ne sait pas si la pratique actuelle se résume à un niveau de la Météo des forêts, ou si le SDIS décide aussi avec d'autres informations (supposé). Il faut le journal des activations du SDIS (à collecter, #41). À défaut, on prend la règle « niveau modéré ou plus » de la Météo des forêts, qui n'existe que de juin à septembre et depuis 2024
- **Testé sur l'historique :** la méthode « deux règles, mêmes départs, jours égaux » a déjà servi deux fois, et elle sépare bien deux règles :
  - la règle combinée de H3 contre le FWI seul : 24 départs contre 23 sur 2023-2025 (#99) ;
  - le seuil propre au 67 contre le seuil régional : −10 %, marge de −21 % à −2 % (fiche de Franck).

### B. Les jours de même danger sans renfort

- **Point de comparaison principal :** les jours au-dessus du seuil, mais après le plafond, dans les mêmes saisons. Le danger est le même (FWI moyen de 24,9, contre 23,2 les jours de renfort, 2017-2025), mais le budget est épuisé : pas de renfort. Le plafond crée ce groupe tout seul : en 2026, il a coupé 40 jours
- **Deux contrôles :**
  - les jours juste sous le seuil : les 20 jours de la saison au FWI le plus haut sans dépasser le seuil ;
  - le **Haut-Rhin (68)** les mêmes jours. C'est le seul département du Grand Est qui passe le critère fixé avant le calcul : ses feux de végétation des SIS suivent ceux du 67 avec une corrélation de rang de 0,83, et dans le même sens 11 années sur 12 ; son FWI quotidien suit celui du 67 à 0,93. Les Vosges (0,66) et la Moselle (0,49) ne passent pas
- **Comparabilité testée sur l'historique** (Grand Est, 2017-2025, avant toute action, `jours.csv`) :

| Type de jour | Jours | Départs | Dont 1 ha ou plus | Marge |
|---|---|---|---|---|
| jours de renfort (règle de Q4) | 131 | 97 | 21 (22 %) | 14 % à 30 % |
| au-dessus du seuil, après le plafond | 155 | 157 | 51 (32 %) | 24 % à 41 % |
| juste sous le seuil | 180 | 72 | 21 (29 %) | 17 % à 41 % |

- **Ce qu'on en lit :** avant l'action, aucun écart ne se distingue du hasard entre les jours de renfort et les jours de comparaison : les marges se recouvrent. Mais la précision est faible : à ±8 points, un écart de 10 points passe inaperçu
- **Ce qui empêche une comparaison parfaite :**
  - les jours après le plafond tombent plus tard dans l'été (juillet, août), avec une végétation plus sèche ;
  - ils n'existent que les saisons où le plafond est atteint : il ne l'a pas été en 2021, 2024 et 2025 ;
  - le 68 a son propre SDIS, et un renfort du 67 peut couvrir des feux près de la limite ;
  - le 68 n'a pas de feux saisis en 2019 ni en 2024.

## 4. La règle de lecture

Fixée le 08/12, avant tout résultat après l'action.

**A. Le choix des jours**

- **À jours égaux, toujours :** la pratique « modéré » déclenche bien plus de jours que la règle (55 dans le 67 en 2026, contre 20). Comparer les deux telles quelles mesurerait surtout le nombre de jours. Chaque saison, on ne garde donc de la règle qui a le plus de jours que ses jours au FWI le plus haut, autant que l'autre en a utilisé : c'est ce qu'elle aurait fait avec le même budget. Les jours économisés, eux, sont lus à part, sur le garde-fou des jours de renfort : c'est le bénéfice qu'en tire le dossier de ROI (séance 4)
- **Calcul de l'effet :** départs couverts par la règle de Q4 − départs couverts par la pratique actuelle ramenée au même nombre de jours, sur les mêmes départs, cumulés sur les saisons 2027 à 2029. Dans le 67 si le SDIS donne son journal d'activations, sinon sur le Grand Est avec la règle « modéré ou plus ». En contrôle, les départs couverts par jour de renfort de chaque règle, sans couper aucun jour
- **On conclut à un effet si :** la borne basse de la marge de l'écart (bootstrap par jour, 95 %) est au-dessus de 0, et si le contrôle va dans le même sens
- **On ne conclut pas si :** la marge contient 0, s'il y a moins de 20 départs, ou si le contrôle va dans l'autre sens. Dans ce cas, on écrit pourquoi, sans changer de règle ni de saisons pour obtenir un effet

**B. L'effet du renfort sur les feux**

- **Calcul de l'effet :** (part de 1 ha ou plus les jours de renfort − part les jours de comparaison) après l'action, sur 2027-2029, moins la même différence avant, sur 2020-2025
- **Données :**
  - les interventions du SDIS 67 pour feux de végétation, avec la date et la surface à l'arrivée (à collecter, #41) ;
  - à défaut, la BDIFF.
- **On conclut à un effet si les cinq conditions tiennent :**
  1. l'effet est négatif et sa marge (bootstrap par jour) exclut 0 ;
  2. chaque type de jour a au moins 20 départs, avant comme après ;
  3. aucune alerte de saisie : nombre de départs sous son seuil d'alerte, départements renseignés stables ;
  4. le nombre de départs par jour de renfort n'a pas monté au-delà du bruit. Sinon, c'est peut-être l'effet de détection : on lit à la place le **nombre** de feux de 1 ha ou plus par jour de renfort ;
  5. dans le 68, la même différence ne bouge pas dans le même sens.
- **On ne conclut pas** si une seule condition manque. On écrit laquelle

## 5. Les limites

- **Le 67 a trop peu de feux dans la BDIFF** : 19 départs les jours de renfort en 9 saisons, 8 les jours juste sous le seuil, 11 après le plafond. Avec la BDIFF seule, B ne se lira pas avant de longues années. Les interventions du SDIS 67 sont la condition pour conclure : des centaines de feux de végétation par an (214 en 2024, 1 433 en 2015)
- **Un feu évité ne se voit pas.** Si une patrouille empêche un départ, il n'apparaît dans aucune donnée. Le plan mesure la taille des feux, pas les départs évités
- **Couvert ne veut pas dire éteint plus tôt.** A dit que la règle choisit les bons jours, pas que le renfort sert à quelque chose : c'est l'objet de B
- **Le FWI observé fait mieux que la prévision de la veille.** Le SDIS décide la veille : A surestime un peu ce que ferait la règle en vrai
- **Le délai de la BDIFF** : la saison 2029 sera publiée en 2030
- **Le plan ne dit pas si le dispositif vaut son coût.** C'est le dossier de ROI (séance 4), qui reprendra les écarts de ce plan

