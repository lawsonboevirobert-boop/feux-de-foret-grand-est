# Glossaire du dossier KPI

Tous les termes dont on se sert dans les fichiers de `kpi/` : ceux du cours de KPI, ceux de nos indicateurs et ceux de nos données. Avec ces définitions, on doit pouvoir refaire nos calculs et trouver les mêmes chiffres.

Le glossaire de l'UE01.A (`docs/glossaire.md`) décrit les sources et le dispositif. Quand un terme est dans les deux, la définition qui compte pour nos indicateurs est celle d'ici. Les cas où deux définitions se contredisent sont tranchés dans la dernière partie.

Statuts :

- **cours** : définition donnée par la consigne ou les séances de KPI ;
- **vérifié** : confirmé par une source officielle (lien dans la ligne ou en bas) ;
- **définition du groupe** : convention fixée par nous pour nos calculs ;
- **à vérifier** : provisoire, la question ouverte est écrite.

## 1. Les termes du cours de KPI

### Diagnostic et objectifs

| Terme | Définition | Statut |
|---|---|---|
| établi | Ce qui s'appuie sur une citation de la commande ou sur un résultat de nos analyses, avec le lien. | cours |
| supposé | Tout le reste. Une hypothèse n'est jamais présentée comme un fait. | cours |
| hypothèse stratégique | Une hypothèse sur un niveau supposé du diagnostic, écrite en deux morceaux : la pièce qui la fonde, et ce qui la confirmerait ou l'infirmerait. Elle se termine par un verdict : confirmée, infirmée, ou « les données ne permettent pas de trancher ». | cours |
| objectif SMART | Un résultat, une échéance et une condition, qu'on peut juger critère par critère : spécifique, mesurable, atteignable, réaliste, temporel. | cours |
| situation de référence | La valeur de départ de l'indicateur, avant l'action, notée [x %] en séance 1 puis mesurée sur la couche nettoyée du pipeline en séance 3 ([a %]). Sans elle, un objectif n'est pas testable. Voir aussi « baseline » et la partie 4. | cours |

### Fiches indicateurs

| Terme | Définition | Statut |
|---|---|---|
| KPI principal | L'indicateur qui guide une décision. Un seul par décision du SDIS. | cours |
| KPI secondaire | Un indicateur qui complète le principal sur une autre décision ou un autre angle. | cours |
| garde-fou | Un indicateur qui ne mesure pas la même chose que le KPI et qui signale quand on fait monter le KPI sans rien améliorer : contrepoids, volume, plancher, règle fixée à l'avance. | cours |
| contexte | Un chiffre qui aide à lire le jeu mais ne déclenche aucune décision. | cours |
| écarté | Un indicateur retiré du jeu. Test : si sa valeur double, qui fait quoi de différent ? Si personne, il est écarté. | cours |
| métrique de vanité | Un chiffre qui peut monter ou baisser sans que personne ne change de décision. C'est la raison la plus courante d'écarter un indicateur. | cours |
| RACER | Les cinq critères d'un bon indicateur : Relevant (il répond à la décision), Accepted (le décideur l'accepte), Credible (on peut lui faire confiance), Easy (il se calcule sans effort démesuré), Robust (il résiste aux choix de calcul et au hasard). Un indicateur qui n'est pas RACER n'est pas fini. | cours |
| lignes utilisables | La part des lignes de la source où tous les champs de la formule sont remplis. | cours |
| proxy | Une donnée disponible prise à la place de celle qu'on voudrait, en disant ce qu'elle mesure mal. Exemple : le FWI de Copernicus à la place du niveau officiel de la Météo des forêts. | cours |
| biais (sens du biais) | Ce que le proxy fausse, et dans quel sens : il surestime ou il sous-estime la vraie valeur. | cours |
| détournement | La façon dont quelqu'un pourrait faire monter l'indicateur sans servir l'objectif : par qui, comment, avec quel effet. | cours |
| risque résiduel | Ce que le garde-fou ne voit pas. | cours |
| pre-mortem | On imagine que l'indicateur a échoué dans un an et on écrit pourquoi : trois raisons plausibles, classées par probabilité et par gravité, avec un garde-fou pour les deux premières. | cours |
| propriétaire | Qui calcule le chiffre et qui le relit. | cours |
| décision éclairée | Ce que la valeur change pour le décideur. Dans nos fiches, la ligne « Décision du SDIS ». | cours |

### Mesurer une variation (séance 3)

| Terme | Définition | Statut |
|---|---|---|
| référence | La situation à laquelle on compare une nouvelle valeur, choisie avant de regarder les résultats. Elle tient compte de la saisonnalité : on compare des périodes équivalentes. | cours |
| tendance | L'évolution de long terme d'une série : hausse, baisse ou stagnation. On la cherche avant d'estimer le bruit, en comparant les moyennes de blocs d'années successifs. | cours |
| saisonnalité | Un motif qui revient à intervalle régulier : moins de feux en juin qu'en août, en semaine qu'au week-end. | cours |
| résidu | Ce qui reste d'une série une fois la tendance et la saisonnalité retirées. C'est là qu'on lit le signal. | cours |
| bruit | La variation habituelle d'un indicateur d'une année à l'autre dans l'historique, à période équivalente. Une variation déjà observée est « dans le bruit » : elle n'apprend rien. | cours |
| historique retenu | Les années sur lesquelles on estime le bruit, avec la raison du choix. | cours |
| seuil d'alerte | La variation au-delà de laquelle on réagit. Il est placé au-delà de la plus forte variation observée dans l'historique et il est lié à une décision écrite. Ce n'est pas la cible de l'objectif. Si le bruit ne peut pas être estimé, on écrit « non estimable » avec la raison. | cours |
| attribution | Le raisonnement qui isole la part d'une variation causée par l'action, en dehors de la variation naturelle. Trois explications sont à départager : l'action a produit la variation ; autre chose a changé en même temps ; ce n'est pas un vrai changement (bruit, changement de mesure, hasard). | cours |
| groupe de comparaison | Ce qu'on compare à ce qui a reçu l'action : des territoires ou des périodes sans l'action, mais comparables sur ce qui influence l'indicateur. Choisi avant les résultats, avec la même période et la même mesure. La comparabilité se teste sur l'historique. | cours |
| règle de lecture | Fixée avant les résultats : comment l'effet est calculé, à quelle condition on conclut à un effet, à quelle condition on ne conclut pas. | cours |
| effet attribuable | La variation du territoire qui a reçu l'action, moins celle du groupe de comparaison sur la même période. | cours |

### Classement et ROI (séance 4)

| Terme | Définition | Statut |
|---|---|---|
| baseline | Ce qui se passe si on ne fait rien de nouveau. Seul ce que la recommandation ajoute par rapport à la baseline entre dans le ROI. Voir la partie 4 pour le lien avec la situation de référence. | cours |
| coût initial | Ce qu'on paie une fois pour mettre en place la recommandation. | cours |
| coût récurrent | Ce qu'on paie chaque année, y compris le coût de mesurer l'indicateur. | cours |
| coût caché | Un coût qui n'apparaît dans aucun budget, par exemple le temps des agents pris sur d'autres missions. | définition du groupe |
| bénéfice direct, évité, non monétaire | Une recette ; un coût qu'on n'aura pas à payer ; un effet qui ne se chiffre pas en euros. Sans recette, le SDIS n'a que des bénéfices évités ou non monétaires. | cours |
| plafond du bénéfice | Le bénéfice le plus haut possible, calculé sur la couche de données que lisent nos indicateurs. | cours |
| statut d'un chiffre | Sourcé (établi), estimé (calculé avec un chiffre sourcé et une règle écrite) ou hypothèse (supposé). Aucun chiffre n'est donné sans statut. | cours |
| ROI | (bénéfices − coûts) ÷ coûts, sur un horizon écrit. | cours |
| horizon | Le nombre d'années sur lequel on calcule le ROI. | cours |
| flux net, cumul net | Bénéfices moins coûts d'une année ; leur somme année après année. | cours |
| délai de retour | L'année où le cumul net passe au-dessus de zéro, lue avec l'horizon. | cours |
| scénarios | Trois jeux d'hypothèses : prudent, central, optimiste. | cours |
| sensibilité | On fait varier un paramètre à la fois et on regarde si la conclusion change. | cours |
| hypothèse critique | Le paramètre qui fait basculer la décision pour la plus petite variation, en pourcentage. Elle se vérifie par le calcul. | cours |
| baseline reconstituée | La pratique actuelle supposée (déclencher dès le niveau « modéré », ou dès « élevé », sans plafond), reconstituée avant 2024 avec le FWI du 67 au seuil qui donne autant de jours que la Météo des forêts, sur les jours de juin à septembre 2024-2026 où l'on a à la fois le niveau et le FWI. | définition du groupe |
| journée-département | Un jour de renfort dans un département. Sert à comparer une règle par département (la Météo des forêts) et une règle pour tout le Grand Est (10 journées-départements par jour). | définition du groupe |

## 2. Les termes de nos indicateurs

### Le dispositif et le seuil

| Terme | Définition | Statut |
|---|---|---|
| dispositif renforcé | Les moyens supplémentaires que le SDIS 67 active quand le danger est jugé élevé : patrouilles, guet. Contenu exact et coût par jour inconnus (#41). | à vérifier (SDIS 67) |
| jour de renfort | Un jour de mars à octobre où la règle de déclenchement active le dispositif renforcé. Dans nos calculs, c'est un jour simulé : personne n'a vraiment renforcé ce jour-là. C'est aussi l'unité du dossier de ROI, faute de prix public d'une journée (#41) : pour avoir des euros, on multiplie par ce prix, et le ROI n'en dépend pas. | définition du groupe |
| règle de déclenchement | Ce qui décide si un jour est un jour de renfort : un score (le FWI, ou le score de la règle combinée) comparé à un seuil de déclenchement. | définition du groupe |
| seuil de déclenchement | La valeur du score au-dessus de laquelle un jour est un jour de renfort (strictement au-dessus). Pour le FWI seul, c'est la valeur dépassée en moyenne 20 jours par saison sur les années de calage. Exemple : 23,0 calé sur 2017-2022. | définition du groupe |
| budget de jours | Le nombre de jours de renfort que le SDIS peut payer par saison. On suppose 20 et on donne aussi les résultats pour 10 et 30 jours, en attendant le chiffre du SDIS (#41). | supposé |
| plafond de jours | Une fois le budget de la saison atteint, la règle ne déclenche plus. Les jours sont pris dans l'ordre du calendrier, puisque le jour où l'on décide, on ne connaît pas la suite de la saison. | définition du groupe |
| seuil recalé | Avant chaque saison, le seuil est recalculé sur les 11 saisons précédentes pour viser le budget. | définition du groupe |
| règle de Q4 | La règle qu'on recommande : FWI seul, seuil recalé avant chaque saison, avec un plafond de 20 jours. | définition du groupe |
| règle combinée (H3) | Une régression de Poisson par secteur et par jour sur le FWI, le type de jour, l'historique de départs du secteur et la part de résineux. Testée contre le FWI seul et non retenue (#99). | définition du groupe |
| seuil régional, seuil propre au 67 | Le seuil calé sur le FWI du Grand Est, ou sur le FWI du 67 seul, avec la même méthode (20 jours par saison sur 2006-2016). | définition du groupe |

### Ce que comptent nos KPI

| Terme | Définition | Statut |
|---|---|---|
| départ de feu | Tout feu enregistré dans la BDIFF, quelle que soit sa surface, sans le doublon probable de Haguenau (règle B3). Les feux éteints avant d'être saisis ne sont pas comptés. | définition du groupe |
| feu de 1 ha ou plus | Un départ dont la surface parcourue (`Surface parcourue (m2)` de la BDIFF) est d'au moins 10 000 m². | définition du groupe |
| départ couvert | Un départ de feu survenu un jour de renfort, dans la zone du KPI (le Grand Est pour le KPI principal, le 67 pour la fiche de Franck). | définition du groupe |
| taux de départs couverts | Départs couverts ÷ départs de la période, dans la zone. Toujours affiché avec le nombre de jours de renfort utilisés. | définition du groupe |
| précision | Jours de renfort avec au moins un départ ÷ jours de renfort. | définition du groupe |
| fausse alerte | Un jour de renfort sans aucun départ. Le nombre de fausses alertes est jours de renfort − jours de renfort avec feu. | définition du groupe |
| feu manqué | Un départ survenu un jour qui n'est pas un jour de renfort. | définition du groupe |
| gain sur le hasard | Part des départs couverts ÷ part des jours de renfort parmi les jours de mars à octobre des saisons jugées. À 1, la règle ne fait pas mieux que des jours tirés au hasard. | définition du groupe |
| écart relatif (fiche de Franck) | (départs couverts par le seuil propre − départs couverts par le seuil régional) ÷ départs couverts par le seuil régional, dans le 67. | définition du groupe |
| communes prioritaires (secteurs prioritaires, communes régulières) | Les communes du 67 qui ont eu des départs de mars à octobre sur au moins 2 saisons de la période de classement, classées avant la saison mesurée : nombre de saisons avec un départ, puis surface brûlée, puis code commune (règle du 09/12 ; avant, les 10 communes avec le plus de départs). | définition du groupe |
| cause connue | Un départ dont la cause BDIFF n'est pas « inconnue ». Une cause vide reste « inconnue », jamais devinée (règle B9). | définition du groupe |
| cause involontaire | Les causes BDIFF « Involontaire (travaux) » et « Involontaire (particulier) ». | vérifié (`definitions.pdf` de la BDIFF) |
| taux de cause renseignée | Causes connues ÷ départs. | définition du groupe |

### Les périodes et les années

| Terme | Définition | Statut |
|---|---|---|
| saison (mars à octobre) | Du 1er mars au 31 octobre : les jours où le dispositif renforcé peut être lancé et où les moyens fixes sont placés. | définition du groupe |
| année entière | Du 1er janvier au 31 décembre. Le KPI principal compte l'année entière : les départs de novembre à février restent au dénominateur, aucun renfort ne les couvre. | définition du groupe |
| période de publication | Juin à septembre : les mois où la Météo des forêts publie un bulletin. | vérifié (archives Météo des forêts 2024-2026) |
| années de calage, années de test | Les années qui servent à fixer un seuil ou une règle, et celles où on la juge. Elles ne se recouvrent jamais et sont fixées avant les calculs ([décisions](decisions.md), 19/11). | définition du groupe |
| validation glissante | Chaque saison est jugée avec un seuil calé sur les saisons d'avant, donc sans l'avoir vue. Pour la règle de Q4 : 9 saisons jugées, de 2017 à 2025. | définition du groupe |
| plancher de 20 | En dessous de 20 départs (ou 20 causes connues, ou 20 jours de renfort), on ne lit aucun taux : on cumule des saisons ou on écrit « à mesurer ». | définition du groupe |
| saison lisible | Une saison dont le dénominateur atteint le plancher de 20. Seules les saisons lisibles servent de référence et entrent dans le bruit. | définition du groupe |

### L'incertitude

| Terme | Définition | Statut |
|---|---|---|
| marge d'erreur (à 95 %) | L'intervalle où la vraie valeur a 95 chances sur 100 de se trouver, compte tenu du hasard des départs. | cours |
| bootstrap par jour | On tire au hasard des jours entiers, avec remise, et on recalcule le KPI 10 000 fois (graine 2026) ; la marge va du 2,5ᵉ au 97,5ᵉ centile. Les départs d'un même jour partagent la même météo : ils ne sont pas indépendants. C'est la marge qu'on retient. | définition du groupe |
| intervalle de Wilson | La marge classique d'une proportion, si chaque départ était indépendant des autres. Donnée à côté du bootstrap, pour comparaison. | vérifié (méthode statistique standard) |
| variante (test de sensibilité) | Le même KPI recalculé en changeant un seul choix de calcul (pondération du FWI, sans les Vosges, sans 2020 ni 2022, saison seule, budget de 10 ou 30 jours, 67 seul). | définition du groupe |
| corrélation de rang (Spearman) | Elle mesure si deux séries montent et descendent ensemble, sans supposer de relation linéaire : 1 si l'ordre des années est le même, 0 si aucun lien. | vérifié (méthode statistique standard) |
| valeur p | La probabilité d'observer un lien au moins aussi fort par pur hasard, s'il n'y en avait aucun. | vérifié (méthode statistique standard) |

## 3. Les termes de nos données

| Terme | Définition | Statut |
|---|---|---|
| BDIFF | Base de données sur les incendies de forêt en France, gérée par l'IGN pour le ministère de l'Agriculture : un feu par ligne, depuis 2006, à la commune. Notre export : Grand Est 2006-2025, 736 lignes, 735 feux après le retrait du doublon. | vérifié ([bdiff.agriculture.gouv.fr](https://bdiff.agriculture.gouv.fr)) |
| année non renseignée | Une année où un département n'a aucun feu dans la BDIFF : on la traite comme de la sous-saisie, jamais comme « 0 feu » (règle P1). Le 67 en a 12 sur 20. | définition du groupe |
| Météo des forêts | La carte de danger de feu de forêt de Météo-France, par département, publiée chaque jour de la période de publication pour le lendemain (J1) et le surlendemain (J2). | vérifié ([feuxdeforet.fr](https://www.feuxdeforet.fr/moyens-de-lutte/surveillance-et-prevention/meteo-des-forets/)) |
| niveau de danger | Les quatre niveaux de la Météo des forêts : faible, modéré, élevé, très élevé. Le niveau J1 du bulletin du jour J vaut pour le jour J+1 : on décale la date avant toute jointure (règle M5). | vérifié |
| IFM | L'indice forêt météo de Météo-France, adapté de l'indice canadien (Fire Weather Index), calculé avec la température, l'humidité, le vent et la pluie. La Météo des forêts en est tirée. | vérifié |
| FWI (de Copernicus) | Le Fire Weather Index recalculé chaque jour par Copernicus (`fwinx`) sur des mailles de 0,25°. Ce n'est pas l'IFM officiel : c'est notre proxy du niveau de danger, disponible toute l'année et depuis 1940. | vérifié |
| maille | Une case de la grille du FWI : 0,25° de côté, environ 28 × 18 km dans le Grand Est. Chaque commune est rattachée à la maille qui contient son point (règle F4). | vérifié |
| FWI d'un département | La moyenne du FWI des communes du département, chaque commune avec la valeur de sa maille, pondérée par sa surface de forêt (`fwi_moyen` de `jour_departement.csv`). | définition du groupe |
| FWI du Grand Est | La moyenne des FWI des départements, pondérée par leur surface de forêt. Elle revient à pondérer chaque commune par sa forêt. | définition du groupe |
| feux de végétation des SIS | Le nombre annuel d'interventions des services d'incendie pour feux de végétation, par département. Pas de date ni de commune. Détail disponible pour 2008, 2009 et 2014 à 2024. | vérifié ([fiche interventions des SIS](../docs/sources/fiche-interventions-sis.md)) |
| couche nettoyée | Les tables de `data/processed/` produites par `python -m src.nettoyage` (`feux_travail.csv`, `jour_departement.csv`, `foret_commune.csv`). Tous nos KPI sont calculés sur elle. | définition du groupe |
| commune (COG 2026) | Chaque feu est rattaché au code de sa commune au code officiel géographique 2026, pour suivre les fusions de communes. | vérifié |

## 4. Les définitions qui se contredisent, et ce qu'on a tranché

| Terme | Ce qui se contredit | Ce qu'on retient, et pourquoi |
|---|---|---|
| seuil | Le mot sert à quatre choses : le niveau de la Météo des forêts à partir duquel le SDIS déclenche (glossaire UE01.A), la valeur du FWI au-dessus de laquelle on renforce (nos fiches), la variation qui déclenche une alerte (cours), et les 20 départs minimum pour lire un taux | On dit toujours lequel : **seuil de déclenchement** (une valeur du score, FWI ou niveau), **seuil d'alerte** (une variation de l'indicateur), **plancher de 20** (un volume), **seuil de décision** (le +20 % de la fiche de Franck). Un « seuil » sans précision dans nos fichiers est le seuil de déclenchement |
| situation de référence, référence, baseline | Le cours emploie « situation de référence » pour la valeur de départ de l'objectif (séance 1), « référence » pour la valeur à laquelle on compare une nouvelle mesure (séance 3), et « baseline » pour le monde sans le projet dans le ROI (séance 4) ; une diapositive de la séance 3 les assimile | Trois choses différentes : la **situation de référence** est un chiffre (la valeur de départ, mesurée) ; la **référence** est un point de comparaison pour lire une variation (la saison précédente, par exemple) ; la **baseline** est un scénario (ne rien changer au dispositif actuel). La situation de référence mesure la baseline aujourd'hui |
| départ couvert | Le glossaire de l'UE01.A le définit pour un jour **et un secteur** ; nos KPI le comptent pour un jour où la règle de la **zone** déclenche (Grand Est, ou 67) | La définition des KPI : un jour de renfort dans la zone du KPI. Le secteur n'entre que dans la règle combinée de H3, qui n'est pas retenue |
| fausse alerte, feu manqué | L'UE01.A part du niveau **prévu la veille** par la Météo des forêts ; nos KPI partent des jours de renfort de la règle, simulés avec le FWI **observé** | Pour les KPI : la définition par les jours de renfort. On sait que le FWI observé surestime ce qu'une règle réelle ferait (biais écrit dans la fiche du KPI principal) |
| saison | « Saison feux » (glossaire UE01.A, mars à octobre) et « saison » de la Météo des forêts (juin à septembre, les mois publiés) | **Saison** = mars à octobre. Juin à septembre s'appelle la **période de publication** |
| feu | La BDIFF compte les feux de **forêt** (et landes, broussailles) un par un ; les SIS comptent des **interventions** pour feux de **végétation**, champs et bords de route compris | Nos KPI ne comptent que les feux de la BDIFF. Les chiffres des SIS ne servent qu'à dire si une année est bien saisie, et ils sont comparés en rang, jamais en nombre |
| taux de feux couverts, taux de départs couverts | Deux noms pour le même calcul (analyse de Lawson, puis fiches) | **Taux de départs couverts** partout |
| secteur | « Secteur » veut dire commune dans la fiche de Firas, et communes d'un département dans une maille pour la règle de H3 | Dans la fiche de Firas, on dit **commune prioritaire** ; « secteur » est réservé à H3 |
