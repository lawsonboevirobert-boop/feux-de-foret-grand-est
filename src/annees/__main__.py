"""Comparer les années de 2006 à 2026.

    python -m src.annees

Lit les tables du nettoyage (data/processed/) et les bulletins bruts de la Météo des forêts (pour la prévision
à deux jours), et écrit dans docs/analyse/annees/ : comparaison.csv, correlations.json et les trois tables meteo_*.csv.
"""

import json
import sys
from pathlib import Path

import pandas as pd

from . import comparaison, meteo_des_forets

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

    # 5 et pas 5.0, même quand une ligne est vide (2026 sans FWI sur une machine) : le fichier ne change pas d'un poste à l'autre
    for compte in ["feux_bdiff", "feux_vegetation_sis", "feux_vegetation_sis_67",
                   "jours_fwi_au_dessus_du_seuil", "jours_au_dessus_mars_aout"]:
        table[compte] = table[compte].astype("Int64")   # 5 et pas 5.0 ; une case vide reste vide
    SORTIE.mkdir(parents=True, exist_ok=True)
    table.round({"fwi_moyen": 2, "fwi_moyen_mars_aout": 2}).to_csv(SORTIE / "comparaison.csv", index=False)
    (SORTIE / "correlations.json").write_text(json.dumps({k: (float(f"{v:.2g}") if k.startswith("p_") else round(v, 3)) if isinstance(v, float) else v
                                                          for k, v in corr.items()}, indent=2) + "\n", encoding="utf-8")
    print(table.round(1).to_string(index=False))
    print(f"\ncorrélation de rang, FWI moyen et feux de végétation des SIS ({corr['annees']} années) : {corr['fwi_moyen']:.2f}")
    print(f"jours au-dessus du seuil et feux de végétation des SIS : {corr['jours_fwi_au_dessus_du_seuil']:.2f}")
    print(f"FWI moyen du Grand Est et feux de végétation du Bas-Rhin : {corr['fwi_moyen_67']:.2f}")
    print(f"valeurs p : {corr['p_fwi_moyen']:.5f}, {corr['p_jours_fwi_au_dessus_du_seuil']:.5f}, {corr['p_fwi_moyen_67']:.3f}")

    meteo(jd)


def bulletins_bruts():
    """Les bulletins tels que publiés, avec la prévision à deux jours (niveau_j2) que le nettoyage ne garde pas.
    Le séparateur change selon l'année (règle M1), d'où sep=None. Les règles M2 à M4 de `regles.md` sont appliquées
    ici aussi : département sur deux chiffres (M2), niveaux de 1 à 4 (M3), un bulletin par jour et par département,
    le dernier publié (M4)."""
    morceaux = []
    for fichier in sorted((RACINE / "data" / "raw" / "meteo_des_forets").glob("mdf_*.csv.gz")):
        b = pd.read_csv(fichier, sep=None, engine="python", dtype=str)
        morceaux.append(pd.DataFrame({
            "publie": b["date"],
            "emis": pd.to_datetime(b["date"].str[:10]),
            "departement": b["num_dep"].str.zfill(2),           # « 8 » en 2024-2025, « 08 » en 2026 (règle M2)
            "niveau_j1": b["niveau_j1"], "niveau_j2": b["niveau_j2"],
        }))
    if not morceaux:
        sys.exit("pas de bulletin dans data/raw/meteo_des_forets : lancer `python -m src.recuperation mdf`")
    b = pd.concat(morceaux, ignore_index=True)
    avant = len(b)
    b = b[b["niveau_j1"].isin(list("1234")) & b["niveau_j2"].isin(list("1234"))]                      # M3
    b = b.sort_values("publie").drop_duplicates(["emis", "departement"], keep="last").drop(columns="publie")  # M4
    print(f"bulletins bruts : {avant} lignes, {avant - len(b)} écartées par M3 et M4")
    return b.reset_index(drop=True)


def meteo(jd):
    """2026 vue par la Météo des forêts, à côté de 2024 et 2025."""
    mdf = lire("meteo_des_forets.csv", parse_dates=["date"])[["date", "departement", "niveau"]]
    mdf["niveau"] = mdf["niveau"].astype(int)
    jours = meteo_des_forets.jours_par_annee(mdf)
    medianes, rangs = meteo_des_forets.fwi_par_niveau(mdf[mdf["departement"].isin(comparaison.GRAND_EST)], jd)
    bulletins = bulletins_bruts()
    j2 = meteo_des_forets.fiabilite_j2(bulletins[bulletins["departement"].isin(comparaison.GRAND_EST)])

    jours.to_csv(SORTIE / "meteo_jours_par_departement.csv", index=False)
    medianes.round(2).to_csv(SORTIE / "meteo_fwi_par_niveau.csv", index=False)
    j2.round(3).to_csv(SORTIE / "meteo_prevision_j2.csv", index=False)

    ge = jours[jours["departement"].isin(comparaison.GRAND_EST)].groupby("annee")[["modere_ou_plus", "eleve_ou_plus"]].sum()
    print("\nMétéo des forêts, 4 juin - 30 septembre, Grand Est (jours x département) :")
    print(ge.to_string())
    for a, g in jours.groupby("annee"):
        x = g.set_index("departement")["modere_ou_plus"]
        rang = int(x.rank(ascending=False, method="min")["67"])
        print(f"{a} : France, département médian {x.median():.0f} jours ; Bas-Rhin {x['67']} jours, {rang}e sur {len(x)}")
    print("\nFWI médian selon le niveau, Grand Est :")
    print(medianes.pivot(index="niveau", columns="annee", values="median").round(1).to_string())
    print("corrélation de rang FWI / niveau :", {a: round(v, 2) if v is not None else None for a, v in rangs.items()})
    print("\nprévision à deux jours, Grand Est :")
    print(j2.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
