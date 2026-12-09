"""La baseline (la pratique actuelle) et la recommandation, saison par saison, dans le Bas-Rhin.

La pratique actuelle n'est pas publiée (#41) : on suppose que le SDIS 67 déclenche le dispositif renforcé chaque
jour où la Météo des forêts annonce au moins un niveau donné (« modéré » ou « élevé »), sans plafond.
La Météo des forêts n'existe que de juin à septembre et depuis 2024. Pour remonter à 2017, on la reconstitue avec
le FWI du 67 : le seuil de FWI qui donne, de juin à septembre 2024-2026, autant de jours que le niveau visé.
C'est un proxy (statut « estimé ») : il garde le nombre de jours, pas forcément les mêmes jours.
"""

import numpy as np
import pandas as pd

MOIS_PUBLICATION = [6, 7, 8, 9]
ANNEES_MDF = [2024, 2025, 2026]
BUDGET = 20


def jours_apparies(jour_departement, departement="67"):
    """Les jours de juin à septembre 2024-2026 où il y a à la fois le niveau de la Météo des forêts et le FWI.
    On ne compte les jours d'un niveau et on ne cherche le seuil de FWI que sur ces jours-là : sans le fichier FWI
    d'une année (2026 sur une machine qui ne l'a pas), compter ses jours de Météo des forêts sans son FWI ferait
    tomber le seuil, et changerait tout le ROI sans prévenir."""
    d = jour_departement[jour_departement["departement"] == departement].set_index("date")
    d = d[d.index.month.isin(MOIS_PUBLICATION) & d.index.year.isin(ANNEES_MDF)]
    return d[d["niveau"].notna() & d["fwi_moyen"].notna()]


def seuil_equivalent(jour_departement, niveau, departement="67"):
    """Le FWI du département dépassé (au sens large) autant de jours que le niveau de la Météo des forêts, sur les
    jours appariés de juin à septembre 2024-2026. Rend aussi ce nombre de jours. NaN si aucun jour n'atteint le niveau."""
    d = jours_apparies(jour_departement, departement)
    n = int((d["niveau"].astype(int) >= niveau).sum())
    if n == 0:
        return float("nan"), 0
    return float(np.sort(d["fwi_moyen"].to_numpy())[::-1][n - 1]), n


def annees_manquantes(jour_departement, departement="67"):
    """Les années de la Météo des forêts sans aucun jour apparié avec le FWI : à signaler, le calage est plus court."""
    d = jours_apparies(jour_departement, departement)
    return [a for a in ANNEES_MDF if a not in set(d.index.year)]


def jours_mdf(jour_departement, niveau, annee, departement="67"):
    """Les jours où la vraie Météo des forêts a annoncé au moins `niveau` dans le département, une saison donnée
    (sourcé, archives de la Météo des forêts)."""
    d = jour_departement[jour_departement["departement"] == departement]
    d = d[(d["date"].dt.year == annee) & d["niveau"].notna()]
    return int((d["niveau"].astype(int) >= niveau).sum())


def jours_baseline(jour_departement, seuil, annees, departement="67"):
    """Les jours de la pratique actuelle reconstituée : juin à septembre, FWI du département au moins au seuil."""
    d = jour_departement[jour_departement["departement"] == departement].set_index("date")["fwi_moyen"]
    x = d[d.index.month.isin(MOIS_PUBLICATION) & d.index.year.isin(list(annees))]
    return pd.DatetimeIndex(x[x >= seuil].index)


def plafond_couverts(feux, annees, budget=BUDGET):
    """Le plus de départs qu'on puisse couvrir avec `budget` jours par saison, en choisissant après coup les jours
    qui ont eu le plus de départs : le plafond du bénéfice sur la couche nettoyée."""
    total = 0
    for a in annees:
        f = feux[feux["date"].dt.year == a]
        total += int(f.groupby("date").size().sort_values(ascending=False).head(budget).sum())
    return total


def par_saison(feux, jours_base, jours_q4, annees, renseignees, budget=BUDGET):
    """Une ligne par saison : jours et départs couverts de la baseline et de la règle de Q4.
    Les départs ne comptent que les années où la BDIFF est renseignée dans le département (règle P1)."""
    jours_base, jours_q4 = pd.DatetimeIndex(jours_base), pd.DatetimeIndex(jours_q4)
    lignes = []
    for a in annees:
        f = feux[feux["date"].dt.year == a]
        lisible = a in renseignees
        jb, jq = jours_base[jours_base.year == a], jours_q4[jours_q4.year == a]
        lignes.append({
            "saison": a, "bdiff_renseignee": lisible, "jours_baseline": len(jb), "jours_q4": len(jq),
            "jours_au_dela_du_budget": max(len(jb) - budget, 0),
            "departs": len(f) if lisible else np.nan,
            "couverts_baseline": int(f["date"].isin(jb).sum()) if lisible else np.nan,
            "couverts_q4": int(f["date"].isin(jq).sum()) if lisible else np.nan,
            "plafond_couverts": plafond_couverts(f, [a], budget) if lisible else np.nan,
        })
    return pd.DataFrame(lignes)


def ecarts(saisons, jusqu_a=2025):
    """Les deux écarts par saison qui font le ROI, sur les saisons jugées (jusqu'à 2025) :
    jours économisés (jours de la baseline − jours de la règle, toutes les saisons, le FWI est complet) et
    départs couverts gagnés (règle − baseline, seulement les saisons où la BDIFF est renseignée)."""
    s = saisons[saisons["saison"] <= jusqu_a]
    r = s[s["bdiff_renseignee"]]
    return {
        "saisons": len(s), "saisons_renseignees": len(r),
        "jours_economises": float((s["jours_baseline"] - s["jours_q4"]).mean()),
        "couverts_gagnes": float((r["couverts_q4"] - r["couverts_baseline"]).mean()),
        "jours_au_dela_du_budget": float(s["jours_au_dela_du_budget"].mean()),
        "plafond_couverts_gagnes": float((r["plafond_couverts"] - r["couverts_baseline"]).mean()),
    }


def annees_renseignees(jour_departement, departement="67"):
    d = jour_departement[(jour_departement["departement"] == departement)
                         & (jour_departement["statut_bdiff"] == "renseigné")]
    return sorted(set(d["date"].dt.year))

