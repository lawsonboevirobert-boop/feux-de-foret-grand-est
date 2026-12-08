"""Deux points de comparaison pour le plan d'attribution (kpi/03_attribution.md), testés sur l'historique.

1. Un autre département, qui ne reçoit pas l'action. Critère fixé avant le calcul (journal du dossier KPI, 08/12) :
   ses feux de végétation des SIS suivent ceux du 67 d'une année à l'autre (corrélation de rang d'au moins 0,7)
   et son FWI quotidien suit celui du 67 (corrélation d'au moins 0,9, mars à octobre 2006-2025).
2. Dans le 67, les jours juste sous le seuil : les 20 jours de la saison au FWI le plus haut sans dépasser le
   seuil recalé. Ils sont comparables si, avant toute action, leurs départs atteignent 1 ha aussi souvent que ceux
   des jours de renfort de la règle de Q4.
"""

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from ..h3 import regle
from ..marges import calcul

SEUIL_SIS = 0.7
SEUIL_FWI = 0.9
JOURS_DE_COMPARAISON = 20


def departements(sis, jour_departement, cible="67", annees_fwi=range(2006, 2026)):
    """Pour chaque département : corrélation de rang des feux de végétation avec la cible, part des années où ils
    varient dans le même sens, corrélation du FWI quotidien, et s'il passe le critère."""
    s = sis.pivot_table(index="annee", columns="departement", values="feux_vegetation").dropna(how="any")
    jd = jour_departement[jour_departement["date"].dt.month.between(3, 10)
                          & jour_departement["date"].dt.year.isin(list(annees_fwi))]
    fwi = jd.pivot(index="date", columns="departement", values="fwi_moyen")
    lignes = []
    for d in s.columns:
        if d == cible:
            continue
        rho, p = spearmanr(s[cible], s[d])
        meme_sens = (np.sign(s[cible].diff()) == np.sign(s[d].diff())).iloc[1:]
        r_fwi = float(fwi[cible].corr(fwi[d]))
        lignes.append({"departement": d, "annees_sis": len(s), "rho_sis": float(rho), "p_sis": float(p),
                       "meme_sens": int(meme_sens.sum()), "variations": len(meme_sens), "r_fwi": r_fwi,
                       "retenu": bool(rho >= SEUIL_SIS and r_fwi >= SEUIL_FWI)})
    return pd.DataFrame(lignes).sort_values("rho_sis", ascending=False).reset_index(drop=True)


def jours_juste_sous(fwi, annees, fenetre=11, n=JOURS_DE_COMPARAISON):
    """Les `n` jours de mars à octobre au FWI le plus haut sans dépasser le seuil recalé de la saison."""
    jours = []
    for a in annees:
        seuil = regle.seuil_cale(fwi, range(a - fenetre, a))
        x = fwi[regle.en_saison(fwi.index) & (fwi.index.year == a)].dropna()
        jours.extend(x[x <= seuil].sort_values(ascending=False).index[:n])
    return pd.DatetimeIndex(sorted(jours))


def part_un_hectare(feux, jours, nom):
    """Part des départs de ces jours qui atteignent 1 ha, avec sa marge (bootstrap par jour)."""
    f = feux[feux["date"].isin(jours)]
    grand = f["surface_parcourue_ha"] >= 1
    bas, haut = calcul.bootstrap_part(f["date"], grand) if len(f) else (np.nan, np.nan)
    return {"jours": nom, "nb_jours": len(jours), "departs": len(f), "departs_1ha": int(grand.sum()),
            "part_1ha": float(grand.mean()) if len(f) else np.nan, "bas": bas, "haut": haut}
