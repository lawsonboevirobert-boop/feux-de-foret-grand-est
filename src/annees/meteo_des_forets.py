"""2026 vue par la Météo des forêts : la seule source de 2026 complète, mais un niveau de danger, pas un nombre de feux.

Trois mesures :
- les jours au niveau « modéré » ou plus, à fenêtre égale d'une année à l'autre (4 juin - 30 septembre) ;
- l'accord entre le FWI de Copernicus et le niveau officiel, jour par jour et département par département ;
- la fiabilité de la prévision à deux jours (J2) : le niveau annoncé deux jours avant, comparé à celui annoncé la veille (J1).
"""

import pandas as pd

FENETRE = ("06-04", "09-30")   # la période publiée les trois années ; 2026 a commencé le 28/05 et fini le 06/10


def dans_la_fenetre(dates):
    md = pd.DatetimeIndex(dates).strftime("%m-%d")
    return (md >= FENETRE[0]) & (md <= FENETRE[1])


def jours_par_annee(mdf):
    """Jours au niveau « modéré » ou plus, et « élevé » ou plus, par année et département, dans la fenêtre commune.
    `mdf` : date (jour visé), departement, niveau."""
    m = mdf[dans_la_fenetre(mdf["date"])].assign(annee=pd.DatetimeIndex(mdf["date"]).year[dans_la_fenetre(mdf["date"])])
    return (m.assign(modere_ou_plus=m["niveau"] >= 2, eleve_ou_plus=m["niveau"] >= 3)
             .groupby(["annee", "departement"])[["modere_ou_plus", "eleve_ou_plus"]].sum().astype(int).reset_index())


def fwi_par_niveau(mdf, jour_departement):
    """FWI médian du département selon le niveau officiel du jour, et corrélation de rang par année."""
    x = mdf.merge(jour_departement[["date", "departement", "fwi_moyen"]], on=["date", "departement"]).dropna(subset=["fwi_moyen"])
    x = x.assign(annee=pd.DatetimeIndex(x["date"]).year)
    medianes = x.groupby(["annee", "niveau"])["fwi_moyen"].agg(["median", "count"]).reset_index()
    rangs = {a: float(g["fwi_moyen"].corr(g["niveau"], method="spearman")) if g["niveau"].nunique() > 1 else None
             for a, g in x.groupby("annee")}
    return medianes, rangs


def fiabilite_j2(bulletins):
    """Pour chaque jour visé : le niveau annoncé deux jours avant (J2) et celui annoncé la veille (J1).
    `bulletins` : emis (jour de diffusion), departement, niveau_j1, niveau_j2."""
    j2 = bulletins.assign(vise=bulletins["emis"] + pd.Timedelta(days=2))[["vise", "departement", "niveau_j2"]]
    j1 = bulletins.assign(vise=bulletins["emis"] + pd.Timedelta(days=1))[["vise", "departement", "niveau_j1"]]
    c = j2.merge(j1, on=["vise", "departement"]).dropna()
    c = c.assign(annee=pd.DatetimeIndex(c["vise"]).year, j1=c["niveau_j1"].astype(int), j2=c["niveau_j2"].astype(int))
    lignes = []
    for a, g in c.groupby("annee"):
        alerte_j1, alerte_j2 = g["j1"] >= 2, g["j2"] >= 2
        lignes.append({"annee": a, "jours": len(g), "meme_niveau": float((g["j1"] == g["j2"]).mean()),
                       "modere_ou_plus_en_j1": int(alerte_j1.sum()),
                       "deja_annonces_en_j2": int((alerte_j1 & alerte_j2).sum()),
                       "annonces_en_j2_non_confirmes": int((alerte_j2 & ~alerte_j1).sum())})
    return pd.DataFrame(lignes)
