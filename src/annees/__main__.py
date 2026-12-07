"""Comparer les années de 2006 à 2026.

    python -m src.annees

Lit les tables du nettoyage (data/processed/) et écrit docs/analyse/annees/comparaison.csv.
"""

import json
import sys
from pathlib import Path

import pandas as pd

from . import comparaison

RACINE = Path(__file__).resolve().parents[2]
PROPRE = RACINE / "data" / "processed"
SORTIE = RACINE / "docs" / "analyse" / "annees"
ANNEES = range(2006, 2027)


def lire(nom, **kwargs):
    chemin = PROPRE / nom
    if not chemin.exists():
        sys.exit(f"{nom} introuvable dans data/processed : lancer d'abord `python -m src.nettoyage`")
    return pd.read_csv(chemin, dtype={"departement": str}, **kwargs)


def main():
    jd = lire("jour_departement.csv", parse_dates=["date"])
    feux = lire("feux_travail.csv", parse_dates=["date"])
    sis = lire("interventions_sis.csv")
    fwi = comparaison.fwi_grand_est(jd, lire("foret_commune.csv"))

    table = comparaison.table_annees(feux, jd, sis, fwi, ANNEES)
    corr = comparaison.correlations(table)

    for compte in ["feux_bdiff", "feux_vegetation_sis", "feux_vegetation_sis_67"]:
        table[compte] = table[compte].astype("Int64")   # 5 et pas 5.0 ; une case vide reste vide
    SORTIE.mkdir(parents=True, exist_ok=True)
    table.round({"fwi_moyen": 2, "fwi_moyen_mars_aout": 2}).to_csv(SORTIE / "comparaison.csv", index=False)
    (SORTIE / "correlations.json").write_text(json.dumps({k: round(v, 3) if isinstance(v, float) else v
                                                          for k, v in corr.items()}, indent=2) + "\n", encoding="utf-8")
    print(table.round(1).to_string(index=False))
    print(f"\ncorrélation de rang, FWI moyen et feux de végétation des SIS ({corr['annees']} années) : {corr['fwi_moyen']:.2f}")
    print(f"jours au-dessus du seuil et feux de végétation des SIS : {corr['jours_fwi_au_dessus_du_seuil']:.2f}")
    print(f"FWI moyen du Grand Est et feux de végétation du Bas-Rhin : {corr['fwi_moyen_67']:.2f}")


if __name__ == "__main__":
    main()
