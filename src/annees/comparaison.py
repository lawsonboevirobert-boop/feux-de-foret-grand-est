"""La comparaison des années, source par source.

Les feux de la BDIFF ne se comparent pas d'une année à l'autre : le nombre de départements qui saisissent
change (2 en 2018, 10 en 2025). Les feux de végétation des statistiques des SIS se comparent : tous les
départements, chaque année, mais sans détail de 2010 à 2013 (règle S2). Le FWI de Copernicus se compare
aussi : il est calculé de la même façon tous les jours.
"""

import pandas as pd
from scipy.stats import spearmanr

GRAND_EST = ["08", "10", "51", "52", "54", "55", "57", "67", "68", "88"]
MOIS_SAISON = range(3, 11)              # mars à octobre, comme pour le seuil de renfort
SEUIL_KPI = 23.039392380902445          # seuil du FWI seul calé sur 2017-2022 : valeur de départ du KPI (#98)


def fwi_grand_est(jour_departement, foret_commune):
    """FWI moyen du Grand Est chaque jour : le FWI de chaque département pondéré par sa forêt.
    Même calcul que `fwi_grand_est` dans `src/h3/regle.py` (#99)."""
    foret = foret_commune.groupby("departement")["surface_foret_ha"].sum()
    fwi = jour_departement.pivot(index="date", columns="departement", values="fwi_moyen")
    poids = foret.reindex(fwi.columns)
    return (fwi * poids).sum(axis=1, min_count=1) / fwi.notna().mul(poids).sum(axis=1)


def table_annees(feux, jour_departement, sis, fwi_jour, annees):
    """Une ligne par année : ce que dit chaque source."""
    feux = feux.assign(annee=pd.DatetimeIndex(feux["date"]).year)
    jd = jour_departement.assign(annee=pd.DatetimeIndex(jour_departement["date"]).year)
    sis = sis[sis["departement"].isin(GRAND_EST)]
    fwi = fwi_jour[pd.DatetimeIndex(fwi_jour.index).month.isin(MOIS_SAISON)].dropna()
    fwi_annee = pd.DatetimeIndex(fwi.index).year
    lignes = []
    for a in annees:
        f = feux[feux["annee"] == a]
        renseignes = jd[(jd["annee"] == a) & (jd["statut_bdiff"] == "renseigné")]["departement"].nunique()
        s = sis[sis["annee"] == a]["feux_vegetation"]
        s67 = sis[(sis["annee"] == a) & (sis["departement"] == "67")]["feux_vegetation"]
        w = fwi[fwi_annee == a]
        lignes.append({
            "annee": a,
            "feux_bdiff": len(f) if renseignes else None,
            "departements_renseignes": renseignes,
            # une année sans détail (2010-2013) ou pas encore publiée reste vide, jamais 0 (S2)
            "feux_vegetation_sis": float(s.sum()) if s.notna().any() else None,
            "feux_vegetation_sis_67": float(s67.iloc[0]) if s67.notna().any() else None,
            "fwi_moyen": float(w.mean()) if len(w) else None,
            "jours_fwi_au_dessus_du_seuil": int((w > SEUIL_KPI).sum()) if len(w) else None,
            "dernier_jour_fwi": w.index.max().strftime("%Y-%m-%d") if len(w) else None,
            # mars à août seulement : la seule façon de comparer 2026, dont le FWI s'arrête fin août
            "fwi_moyen_mars_aout": float(w[pd.DatetimeIndex(w.index).month <= 8].mean()) if len(w) else None,
            "jours_au_dessus_mars_aout": int((w[pd.DatetimeIndex(w.index).month <= 8] > SEUIL_KPI).sum()) if len(w) else None,
        })
    return pd.DataFrame(lignes)


def correlations(table):
    """Corrélation de rang (Spearman) entre le FWI de l'année et les feux de végétation des SIS,
    sur les années où les deux existent."""
    t = table.dropna(subset=["feux_vegetation_sis", "fwi_moyen"])
    resultat = {"annees": len(t)}
    for nom, x, y in (("fwi_moyen", "fwi_moyen", "feux_vegetation_sis"),
                      ("jours_fwi_au_dessus_du_seuil", "jours_fwi_au_dessus_du_seuil", "feux_vegetation_sis"),
                      ("fwi_moyen_67", "fwi_moyen", "feux_vegetation_sis_67")):
        rho, p = spearmanr(t[x].astype(float), t[y].astype(float))
        resultat[nom] = float(rho)
        resultat["p_" + nom] = float(p)   # la chance d'un lien aussi fort si le FWI n'avait rien à voir avec les feux
    return resultat
