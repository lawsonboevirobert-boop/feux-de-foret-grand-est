# Dossier KPI : SDIS 67, saison feux 2027

Le dossier du cours « Définir des KPI » (UE01.B). Tout ce qui est évalué est dans ce dossier. Les calculs viennent du pipeline du dépôt (`src/`), lancés sur la couche nettoyée (`data/processed/`), et leurs résultats sont dans `docs/analyse/`. Chaque fichier ci-dessous dit quelle commande refait ses chiffres.

**La commande :** le SDIS 67 veut savoir où concentrer ses moyens contre les départs de feu, et à quel niveau de danger lancer son dispositif renforcé.

## Où trouver chaque partie de la consigne

| Partie | Ce qu'elle demande | Où |
|---|---|---|
| A. Diagnostic (S1) | les quatre niveaux, établi ou supposé ; l'hypothèse stratégique et son verdict ; les limites | [01_diagnostic_objectifs.md](01_diagnostic_objectifs.md), partie 1 |
| B. Objectifs (S1) | question et décision, trois formulations, SMART, situation de référence ; 3 à 5 objectifs retenus | [01_diagnostic_objectifs.md](01_diagnostic_objectifs.md), parties 2 et 3 |
| C. Fiches et jeu v0 (S2) | une fiche par indicateur, RACER, détournement, garde-fou, risque résiduel ; pre-mortem, rôles, écartés | [02_fiches_indicateurs.md](02_fiches_indicateurs.md) |
| D. Référence, bruit, seuil d'alerte (S3) | pour chaque indicateur du jeu ; la valeur mesurée de l'objectif et son calcul ; l'écart visé contre le bruit | [02_fiches_indicateurs.md](02_fiches_indicateurs.md) : tableau du jeu, et fiche de Lawson pour le KPI principal (`python -m src.bruit`) |
| E. Plan d'attribution (S3) | ce qu'on attribue, trois explications, point de comparaison testé sur l'historique, règle de lecture, limites | [03_attribution.md](03_attribution.md) (`python -m src.attribution`) |
| F. Classement (S4) | objectifs classés avec question, impact et coût ; reportés ou abandonnés, pourquoi, et ce que ça coûte | [04_classement.md](04_classement.md) |
| G. ROI de l'objectif de rang 1 (S4) | coûts, bénéfices et statut de chaque chiffre ; ROI, échéancier, trois scénarios, sensibilité, hypothèse critique ; lien avec l'attribution | [05_roi.md](05_roi.md) (`python -m src.roi`) |
| H. Décisions et glossaire | l'historique du bruit, le groupe de comparaison, la période, les objectifs abandonnés ou reportés, les indicateurs impossibles à calculer ; les termes du cours et de nos métriques | [decisions.md](decisions.md) et [glossaire.md](glossaire.md) |

## Qui a fait quoi

- Les objectifs (partie 2 du fichier 01) et les fiches (fichier 02) sont individuels : chacun a écrit et commité les siens.
  - Firas : où renforcer (Q1).
  - Denis : contre quoi faire de la prévention (Q2).
  - Lawson : quand renforcer (Q3, Q4).
  - Franck : un seuil propre au 67 ou non (Q5).
- Le reste est du groupe. Chaque PR est relue par le responsable de son domaine.

## Refaire tous les chiffres

```
python -m src.nettoyage     # la couche nettoyée
python -m src.marges        # marges d'erreur et robustesse des KPI
python -m src.bruit         # référence, bruit, seuil d'alerte
python -m src.attribution   # comparabilité des points de comparaison
python -m src.roi           # dossier de ROI
python -m unittest discover -s tests -t .
```
