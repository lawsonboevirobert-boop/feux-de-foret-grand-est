"""La robustesse du KPI principal : est-ce que la conclusion change quand on change un choix de calcul ?

Le KPI est jugé avec la règle recommandée par Q4 (#103) : avant chaque saison de 2017 à 2025, le seuil de FWI
est recalé sur les 11 saisons précédentes pour viser le budget, puis plafonné à ce budget. Chaque saison est donc
jugée avec un seuil qui ne l'a pas vue (validation glissante) : 9 saisons et 614 départs, au lieu de 3 et 123.

La conclusion est jugée robuste si, dans chaque variante, la règle couvre plus de départs que des jours tirés
au hasard, borne basse de la marge comprise.
"""

import pandas as pd

from ..q4 import regles
from . import calcul

CALAGE = range(2006, 2017)      # la première fenêtre de 11 saisons, comme dans Q4
TEST = list(range(2017, 2026))
BUDGET = 20


def jours_de_saisons(test):
    """Jours de mars à octobre des seules saisons jugées, et pas de l'intervalle entre la première et la dernière :
    sans 2020 ni 2022, ces deux saisons ne doivent pas compter dans la part de jours."""
    return sum(regles.jours_de_saison([a]) for a in test)


def juger(fwi, feux, test=TEST, budget=BUDGET, calage=CALAGE):
    """Le KPI avec la règle de Q4 (seuil recalé avec plafond) : départs couverts, marge, jours, gain sur le hasard."""
    jours, _ = regles.regles(fwi, calage, test, budget)["seuil recalé avec plafond"]
    t = feux[feux["date"].dt.year.isin(test)]
    couvert = t["date"].isin(jours)
    k, n = int(couvert.sum()), len(t)
    bas, haut = calcul.bootstrap_part(t["date"], couvert)
    part_des_jours = len(jours) / jours_de_saisons(test)
    return {
        "couverts": k, "departs": n, "taux": k / n if n else float("nan"),
        "bas": bas, "haut": haut, "jours": len(jours),
        "gain": (k / n) / part_des_jours if n and len(jours) else float("nan"),
        # le gain avec la borne basse : la règle bat-elle encore le hasard dans le pire cas plausible ?
        "gain_borne_basse": bas / part_des_jours if len(jours) else float("nan"),
    }


def par_saison(fwi, feux, test=TEST, budget=BUDGET, calage=CALAGE):
    """Le même KPI, saison par saison."""
    jours, seuils = regles.regles(fwi, calage, test, budget)["seuil recalé avec plafond"]
    jours = pd.DatetimeIndex(jours)
    lignes = []
    for a in test:
        t = feux[feux["date"].dt.year == a]
        lignes.append({"saison": a, "seuil": seuils[a], "jours": int((jours.year == a).sum()),
                       "departs": len(t), "couverts": int(t["date"].isin(jours).sum())})
    return pd.DataFrame(lignes)


def sensibilite(variantes):
    """`variantes` : {nom: (fwi, feux, options)}. Une ligne par variante, et si la conclusion tient."""
    lignes = []
    for nom, (fwi, feux, options) in variantes.items():
        r = juger(fwi, feux, **options)
        lignes.append({"variante": nom, **r, "bat_le_hasard": bool(r["gain_borne_basse"] > 1)})
    return pd.DataFrame(lignes)
