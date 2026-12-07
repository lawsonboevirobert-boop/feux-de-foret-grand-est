"""Les marges d'erreur des 4 KPI du jeu v0.

    python -m src.marges

Lit les tables du nettoyage (data/processed/), refait chaque valeur de départ avec la règle de sa fiche,
et écrit docs/analyse/marges/marges.csv.
"""

import sys
from pathlib import Path

import pandas as pd

from ..h3 import regle
from . import calcul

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


if __name__ == "__main__":
    main()
