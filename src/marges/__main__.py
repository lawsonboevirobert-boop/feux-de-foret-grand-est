"""Les marges d'erreur des 4 KPI du jeu v0.

    python -m src.marges

Lit les tables du nettoyage (data/processed/), refait chaque valeur de départ avec la règle de sa fiche,
et écrit docs/analyse/marges/marges.csv.
"""

import sys
from pathlib import Path

import pandas as pd

from ..h3 import regle
from . import calcul, robustesse

RACINE = Path(__file__).resolve().parents[2]
PROPRE = RACINE / "data" / "processed"
SORTIE = RACINE / "docs" / "analyse" / "marges"

# les secteurs prioritaires du 67 classés sur 2020-2023 (fiche de Firas, kpi/02)
SECTEURS_2020_2023 = ["67180", "67482", "67291", "67377", "67254", "67436", "67003", "67522", "67544", "67179"]


def lire(nom, **kwargs):
    chemin = PROPRE / nom
    if not chemin.exists():
        sys.exit(f"{nom} introuvable dans data/processed : lancer d'abord `python -m src.nettoyage`")
    return pd.read_csv(chemin, dtype={"departement": str, "code_commune_2026": str}, **kwargs)


def ligne(kpi, fiche, k, n, wilson, boot, valeur=None, unite="part"):
    return {"kpi": kpi, "fiche": fiche, "numerateur": k, "denominateur": n,
            "valeur": valeur if valeur is not None else k / n, "unite": unite,
            "wilson_bas": wilson[0], "wilson_haut": wilson[1], "bootstrap_bas": boot[0], "bootstrap_haut": boot[1]}


def main():
    jd = lire("jour_departement.csv", parse_dates=["date"])
    foret = lire("foret_commune.csv")
    feux = lire("feux_travail.csv", parse_dates=["date"])
    fwi = regle.fwi_grand_est(jd, foret)
    lignes = []

    # Lawson : taux de départs couverts, FWI seul calé sur 2017-2022, test 2023-2025, Grand Est
    seuil = regle.seuil_cale(fwi, range(2017, 2023))
    jours = regle.jours_de_renfort(fwi, seuil, [2023, 2024, 2025])
    test = feux[feux["date"].dt.year.isin([2023, 2024, 2025])]
    couvert = test["date"].isin(jours)
    k, n = int(couvert.sum()), len(test)
    lignes.append(ligne("taux de départs couverts", "Lawson", k, n, calcul.wilson(k, n),
                        calcul.bootstrap_part(test["date"], couvert)))
    avec_feu = int(jours.isin(test["date"]).sum())
    lignes.append(ligne("précision (garde-fou)", "Lawson", avec_feu, len(jours), calcul.wilson(avec_feu, len(jours)),
                        (float("nan"), float("nan"))))

    # Firas : part des départs dans les 10 secteurs, 67, mars à octobre 2024-2025
    f67 = feux[(feux["departement"] == "67") & feux["date"].dt.year.isin([2024, 2025]) & feux["date"].dt.month.between(3, 10)]
    dans = f67["code_commune_2026"].isin(SECTEURS_2020_2023)
    k, n = int(dans.sum()), len(f67)
    lignes.append(ligne("part des départs dans les 10 secteurs prioritaires", "Firas", k, n, calcul.wilson(k, n),
                        calcul.bootstrap_part(f67["date"], dans)))

    # Denis : part involontaire parmi les causes connues, Grand Est 2006-2025
    connues = feux[feux["cause"].notna() & (feux["cause"] != "inconnue")]
    involontaire = connues["cause"].str.startswith("Involontaire")
    k, n = int(involontaire.sum()), len(connues)
    lignes.append(ligne("part involontaire parmi les causes connues", "Denis", k, n, calcul.wilson(k, n),
                        calcul.bootstrap_part(connues["date"], involontaire)))

    # Franck : écart de départs couverts, seuil propre au 67 contre seuil régional, test 2017-2025
    test_annees, calage = list(range(2017, 2026)), range(2006, 2017)
    fwi67 = jd[jd["departement"] == "67"].set_index("date")["fwi_moyen"]
    j_region = regle.jours_de_renfort(fwi, regle.seuil_cale(fwi, calage), test_annees)
    j_67 = regle.jours_de_renfort(fwi67, regle.seuil_cale(fwi67, calage), test_annees)
    t67 = feux[(feux["departement"] == "67") & feux["date"].dt.year.isin(test_annees)]
    a, b = t67["date"].isin(j_region), t67["date"].isin(j_67)
    bas, haut, p20 = calcul.bootstrap_ecart(t67["date"], a, b)
    lignes.append(ligne("écart seuil propre / seuil régional", "Franck", int(b.sum()), int(a.sum()),
                        (float("nan"), float("nan")), (bas, haut), valeur=(b.sum() - a.sum()) / a.sum(), unite="écart relatif")
                  | {"part_des_tirages_a_plus_20": p20})

    table = pd.DataFrame(lignes)
    SORTIE.mkdir(parents=True, exist_ok=True)
    table.round(4).to_csv(SORTIE / "marges.csv", index=False)
    for _, l in table.iterrows():
        print(f"{l['fiche']:7} {l['kpi']:52} {l['valeur']:7.1%}  Wilson {l['wilson_bas']:6.1%} - {l['wilson_haut']:6.1%}"
              f"   par jour {l['bootstrap_bas']:6.1%} - {l['bootstrap_haut']:6.1%}")
    print(f"Franck : part des tirages où le seuil propre fait au moins +20 % : {table['part_des_tirages_a_plus_20'].dropna().iloc[0]:.1%}")

    robustesse_du_kpi(jd, foret, feux, fwi)


def robustesse_du_kpi(jd, foret, feux, fwi):
    """Le KPI principal sur 9 saisons (règle de Q4) et dans des variantes de calcul."""
    fwi_simple = regle.fwi_grand_est(jd.assign(fwi_moyen=jd["fwi_moyen_simple"]), foret)
    sans_2020_2022 = [a for a in robustesse.TEST if a not in (2020, 2022)]
    variantes = {
        "règle de Q4, 9 saisons (référence)": (fwi, feux, {}),
        "FWI sans pondération par la forêt": (fwi_simple, feux, {}),
        "sans les Vosges (la moitié des feux saisis)": (fwi, feux[feux["departement"] != "88"], {}),
        "sans 2020 ni 2022 (les deux étés qui pèsent le plus)": (fwi, feux, {"test": sans_2020_2022}),
        "saison seule (mars à octobre)": (fwi, feux[feux["date"].dt.month.between(3, 10)], {}),
        "budget de 10 jours par saison": (fwi, feux, {"budget": 10}),
        "budget de 30 jours par saison": (fwi, feux, {"budget": 30}),
        "Bas-Rhin seul (information)": (fwi, feux[feux["departement"] == "67"], {}),
    }
    sens = robustesse.sensibilite(variantes)
    saisons = robustesse.par_saison(fwi, feux)
    sens.round(4).to_csv(SORTIE / "robustesse.csv", index=False)
    saisons.round(2).to_csv(SORTIE / "robustesse_par_saison.csv", index=False)

    print("\nKPI principal, règle de Q4 jugée saison par saison sur 2017-2025 :")
    for _, l in sens.iterrows():
        print(f"  {l['variante']:52} {l['couverts']:4}/{l['departs']:4} = {l['taux']:5.1%}  marge {l['bas']:5.1%} - {l['haut']:5.1%}"
              f"  jours {l['jours']:4}  gain x{l['gain']:.1f} (borne basse x{l['gain_borne_basse']:.1f})"
              f"  {'bat le hasard' if l['bat_le_hasard'] else 'NE BAT PAS le hasard'}")
    print("\npar saison :")
    print(saisons.round(1).to_string(index=False))


if __name__ == "__main__":
    main()
