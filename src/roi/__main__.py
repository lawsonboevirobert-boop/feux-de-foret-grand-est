"""Le dossier de ROI de l'objectif de rang 1 : la règle de Q4 dans le Bas-Rhin, contre la pratique actuelle.

    python -m src.roi

Écrit dans docs/analyse/roi/ :
- saisons.csv : jours et départs couverts de la baseline et de la règle, saison par saison (2017-2026) ;
- ecarts.csv : les deux écarts estimés par saison, et le plafond du bénéfice ;
- scenarios.csv : ROI, délai de retour et totaux des trois scénarios ;
- echeancier.csv : l'échéancier de chaque scénario ;
- sensibilite.csv : un paramètre à la fois, et la variation qui fait basculer la décision ;
- etes.csv : le ROI central selon la part des saisons qui sont des étés comme 2026 (la fréquence qui le fait
  basculer est dans ecarts.csv).
Deux baselines, parce que le seuil actuel du SDIS n'est pas publié (#41) : « modéré ou plus » et « élevé ou plus ».
"""

import sys
from pathlib import Path

import pandas as pd

from ..bruit import series
from ..h3 import regle
from . import baseline, modele

RACINE = Path(__file__).resolve().parents[2]
PROPRE = RACINE / "data" / "processed"
SORTIE = RACINE / "docs" / "analyse" / "roi"
ANNEES = list(range(2017, 2027))
NIVEAUX = {2: "modéré ou plus", 3: "élevé ou plus"}
HORIZON = 5   # saisons 2027 à 2031


def lire(nom, **kwargs):
    chemin = PROPRE / nom
    if not chemin.exists():
        sys.exit(f"{nom} introuvable dans data/processed : lancer d'abord `python -m src.nettoyage`")
    return pd.read_csv(chemin, dtype={"departement": str, "code_commune_2026": str}, **kwargs)


def main():
    jd = lire("jour_departement.csv", parse_dates=["date"])
    foret = lire("foret_commune.csv")
    feux = lire("feux_travail.csv", parse_dates=["date"])
    f67 = feux[feux["departement"] == "67"]
    fwi = regle.fwi_grand_est(jd, foret)
    q4, _ = series.jours_q4(fwi, series.saisons_avec_fwi(fwi, series.REGLE_Q4 + [2026]))
    renseignees = baseline.annees_renseignees(jd)
    manquantes = baseline.annees_manquantes(jd)
    if manquantes:
        print(f"ATTENTION : pas de FWI pour {manquantes}. La baseline est calée sur les seules autres années de la "
              "Météo des forêts : les chiffres ne seront pas ceux du dossier (kpi/05_roi.md).")
    SORTIE.mkdir(parents=True, exist_ok=True)

    toutes_saisons, tous_ecarts, tous_scen, tous_ech, toutes_sens, tous_etes = [], [], [], [], [], []
    q4_2026 = int((pd.DatetimeIndex(q4).year == 2026).sum()) if 2026 in set(pd.DatetimeIndex(q4).year) else None
    for niveau, nom in NIVEAUX.items():
        seuil, n_mdf = baseline.seuil_equivalent(jd, niveau)
        jb = baseline.jours_baseline(jd, seuil, ANNEES)
        s = baseline.par_saison(f67, jb, q4, ANNEES, renseignees)
        toutes_saisons.append(s.assign(baseline=nom))
        e = baseline.ecarts(s)
        tous_ecarts.append({"baseline": nom, "jours_mdf_2024_2026": n_mdf, "seuil_fwi_67": seuil, **e})
        estimes = {k: e[k] for k in modele.ESTIMES}
        # un été comme 2026 : vrais jours de la Météo des forêts (sourcé) − jours de la règle cette saison-là
        if q4_2026 is not None:
            chaud = baseline.jours_mdf(jd, niveau, 2026) - q4_2026
            centre = modele.scenarios(estimes, HORIZON)["central"]
            tous_etes.append(modele.frequence_etes(centre, e["jours_economises"], chaud).assign(baseline=nom))
            tous_ecarts[-1].update({"jours_mdf_2026": baseline.jours_mdf(jd, niveau, 2026), "jours_q4_2026": q4_2026,
                                    "jours_economises_ete_2026": chaud,
                                    "frequence_etes_bascule": modele.frequence_de_bascule(centre, e["jours_economises"], chaud)})
        for scen, p in modele.scenarios(estimes, HORIZON).items():
            ech = modele.echeancier(p)
            tous_ech.append(ech.assign(baseline=nom, scenario=scen))
            tous_scen.append({"baseline": nom, "scenario": scen, **{k: p[k] for k in modele.HYPOTHESES},
                              "couts": ech["couts_initiaux"].sum() + ech["couts_recurrents"].sum(),
                              "benefices": ech["benefices"].sum(), "roi": modele.roi(p),
                              "delai_de_retour": modele.delai_de_retour(p)})
            if scen == "central":
                toutes_sens.append(modele.sensibilite(p).assign(baseline=nom))

    pd.concat(toutes_saisons).to_csv(SORTIE / "saisons.csv", index=False)
    ecarts = pd.DataFrame(tous_ecarts)
    ecarts.round(3).to_csv(SORTIE / "ecarts.csv", index=False)
    scen = pd.DataFrame(tous_scen)
    scen.round(3).to_csv(SORTIE / "scenarios.csv", index=False)
    pd.concat(tous_ech).round(3).to_csv(SORTIE / "echeancier.csv", index=False)
    sens = pd.concat(toutes_sens)
    sens.round(3).to_csv(SORTIE / "sensibilite.csv", index=False)
    if tous_etes:
        pd.concat(tous_etes).round(3).to_csv(SORTIE / "etes.csv", index=False)

    with pd.option_context("display.width", 200, "display.max_columns", 30):
        print(pd.concat(toutes_saisons).to_string(index=False))
        print("\n", ecarts.round(2).to_string(index=False))
        print("\n", scen.round(2).to_string(index=False))
        print("\n", sens.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
