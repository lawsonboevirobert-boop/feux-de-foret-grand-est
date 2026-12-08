"""Le modèle de ROI, compté en jours de renfort.

Le prix d'une journée de renfort n'est pas public (#41). Tous les coûts et les bénéfices sont donc comptés en
« jours de renfort » : pour avoir des euros, on multiplie tout par le prix d'une journée. Le ROI est un rapport :
il ne dépend pas de ce prix.

Les paramètres d'une saison :
- jours_economises : jours de renfort de la baseline − jours de la règle (estimé). Négatif = la règle en ajoute ;
- couverts_gagnes : départs couverts par la règle − par la baseline (estimé). Négatif = la règle en couvre moins ;
- valeur_depart : ce que vaut un départ couvert (dégâts évités), en jours de renfort (hypothèse) ;
- cout_initial : mise en place, une fois (hypothèse) ;
- cout_recurrent : chaque saison, recaler le seuil et mesurer le KPI (hypothèse) ;
- montee : part du bénéfice obtenue la première saison, le temps de roder la règle (hypothèse) ;
- horizon : nombre de saisons.

Ce que la règle ajoute (jours en plus, départs couverts en moins) est un coût récurrent dès la première saison ;
ce qu'elle apporte (jours économisés, départs couverts en plus) est un bénéfice, réduit la première saison.
"""

import numpy as np
import pandas as pd

HYPOTHESES = ["valeur_depart", "cout_initial", "cout_recurrent", "montee"]
ESTIMES = ["jours_economises", "couverts_gagnes"]


def echeancier(p):
    """Une ligne par saison : coûts initiaux, coûts récurrents, bénéfices, flux net et cumul net."""
    lignes, cumul = [], 0.0
    ajoutes = max(-p["jours_economises"], 0) + max(-p["couverts_gagnes"], 0) * p["valeur_depart"]
    apportes = max(p["jours_economises"], 0) + max(p["couverts_gagnes"], 0) * p["valeur_depart"]
    for t in range(1, int(p["horizon"]) + 1):
        initial = p["cout_initial"] if t == 1 else 0.0
        recurrent = p["cout_recurrent"] + ajoutes
        benefice = apportes * (p["montee"] if t == 1 else 1.0)
        flux = benefice - initial - recurrent
        cumul += flux
        lignes.append({"saison": t, "couts_initiaux": initial, "couts_recurrents": recurrent,
                       "benefices": benefice, "flux_net": flux, "cumul_net": cumul})
    return pd.DataFrame(lignes)


def roi(p):
    e = echeancier(p)
    couts = e["couts_initiaux"].sum() + e["couts_recurrents"].sum()
    return float((e["benefices"].sum() - couts) / couts) if couts > 0 else float("inf")


def delai_de_retour(p):
    """La première saison où le cumul net passe à zéro ou au-dessus, ou None dans l'horizon."""
    e = echeancier(p)
    ok = e[e["cumul_net"] >= 0]
    return int(ok["saison"].iloc[0]) if len(ok) else None


def _varier(p, nom, facteur):
    q = dict(p, **{nom: p[nom] * facteur})
    if nom == "montee":
        q["montee"] = min(max(q["montee"], 0.0), 1.0)
    return q


def bascule(p, nom, pas=0.01, limite=10.0):
    """La plus petite variation relative de `nom` (en %, dans un sens ou dans l'autre) qui change le signe du ROI.
    None si aucune variation jusqu'à ±limite × 100 % ne le change."""
    signe = roi(p) > 0
    if p[nom] == 0:
        return None
    for k in np.arange(pas, limite + pas / 2, pas):
        for s in (1, -1):
            if (roi(_varier(p, nom, 1 + s * k)) > 0) != signe:
                return round(float(s * k * 100), 1)
    return None


def sensibilite(p, noms=ESTIMES + HYPOTHESES, variations=(-0.5, -0.2, 0.2, 0.5)):
    """Un paramètre à la fois : le ROI pour chaque variation, et la variation qui fait basculer la décision."""
    lignes = []
    for nom in noms:
        ligne = {"parametre": nom, "valeur": p[nom]}
        for v in variations:
            ligne[f"roi_{int(v * 100):+d}%"] = roi(_varier(p, nom, 1 + v))
        ligne["bascule_en_%"] = bascule(p, nom)
        lignes.append(ligne)
    t = pd.DataFrame(lignes)
    t["ordre"] = t["bascule_en_%"].abs()
    return t.sort_values("ordre", na_position="last").drop(columns="ordre").reset_index(drop=True)


def scenarios(estimes, horizon=5):
    """Prudent, central, optimiste : seules les hypothèses changent, les deux écarts estimés restent ceux des
    données (ils sont testés dans la sensibilité). La valeur d'un départ couvert va dans le sens défavorable au ROI
    pour le scénario prudent : basse si la règle couvre plus de départs, haute si elle en couvre moins."""
    plus = estimes["couverts_gagnes"] >= 0
    valeurs = {
        "prudent": {"valeur_depart": 0.5 if plus else 5.0, "cout_initial": 5.0, "cout_recurrent": 2.0, "montee": 0.25},
        "central": {"valeur_depart": 2.0, "cout_initial": 3.0, "cout_recurrent": 1.0, "montee": 0.5},
        "optimiste": {"valeur_depart": 5.0 if plus else 0.5, "cout_initial": 1.0, "cout_recurrent": 0.5, "montee": 1.0},
    }
    return {nom: {**estimes, **h, "horizon": horizon} for nom, h in valeurs.items()}
