"""Tester sur l'historique les points de comparaison du plan d'attribution.

    python -m src.attribution

Écrit dans docs/analyse/attribution/ : departements.csv (un autre département comme groupe de comparaison)
et jours.csv (les jours juste sous le seuil comme point de comparaison, Grand Est et 67).
"""

import sys
from pathlib import Path

import pandas as pd

from ..bruit import series
from ..h3 import regle
from . import comparabilite

RACINE = Path(__file__).resolve().parents[2]
PROPRE = RACINE / "data" / "processed"
SORTIE = RACINE / "docs" / "analyse" / "attribution"
GRAND_EST = ["08", "10", "51", "52", "54", "55", "57", "67", "68", "88"]


def lire(nom, **kwargs):
    chemin = PROPRE / nom
    if not chemin.exists():
        sys.exit(f"{nom} introuvable dans data/processed : lancer d'abord `python -m src.nettoyage`")
    return pd.read_csv(chemin, dtype={"departement": str, "code_commune_2026": str}, **kwargs)


def main():
    jd = lire("jour_departement.csv", parse_dates=["date"])
    foret = lire("foret_commune.csv")
    feux = lire("feux_travail.csv", parse_dates=["date"])
    sis = lire("interventions_sis.csv")
    sis = sis[sis["departement"].isin(GRAND_EST)]
    SORTIE.mkdir(parents=True, exist_ok=True)

    dep = comparabilite.departements(sis, jd)
    dep.round(3).to_csv(SORTIE / "departements.csv", index=False)
    print("Un autre département que le 67 (critère : SIS >= 0,7 et FWI >= 0,9) :")
    print(dep.round(2).to_string(index=False))

    fwi = regle.fwi_grand_est(jd, foret)
    renfort, avant_plafond = series.jours_q4(fwi)
    lignes = []
    for zone, f in [("Grand Est", feux), ("67", feux[feux["departement"] == "67"])]:
        for periode, annees in [("2017-2025", series.REGLE_Q4), ("2020-2025", series.BDIFF)]:
            sous = comparabilite.jours_juste_sous(fwi, annees)
            r = pd.DatetimeIndex(renfort)[pd.DatetimeIndex(renfort).year.isin(annees)]
            coupe = pd.DatetimeIndex(avant_plafond).difference(pd.DatetimeIndex(renfort))
            coupe = coupe[coupe.year.isin(annees)]
            for nom, jours in [("jours de renfort (règle de Q4)", r), ("juste sous le seuil", sous),
                               ("au-dessus du seuil, après le plafond", coupe)]:
                ligne = comparabilite.part_un_hectare(f[f["date"].dt.year.isin(annees)], jours, nom)
                lignes.append({"zone": zone, "periode": periode, **ligne,
                               "fwi_moyen": float(fwi.reindex(jours).mean()) if len(jours) else float("nan")})
    t = pd.DataFrame(lignes)
    t.round(3).to_csv(SORTIE / "jours.csv", index=False)
    print("\nPart des départs qui atteignent 1 ha, selon le type de jour :")
    print(t.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
