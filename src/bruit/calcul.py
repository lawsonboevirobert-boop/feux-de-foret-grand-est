"""La méthode, la même pour tous les indicateurs (journal des décisions du dossier KPI, 08/12).

- on compare toujours une saison entière à une saison entière, sur la même période de l'année : la saisonnalité
  à l'intérieur de l'année (juin contre août, semaine contre week-end) ne joue pas ;
- une saison est lisible si son dénominateur atteint le plancher de 20 (départs, causes connues ou jours) ;
- la référence d'une saison est la dernière saison lisible avant elle (la précédente, ou la dernière lisible
  si la précédente ne l'est pas : 2025 se compare à 2023, puisque 2024 n'a que 10 départs) ;
- la tendance se cherche avant le bruit : corrélation de rang entre l'année et la valeur, et moyennes par blocs ;
- le bruit est la plus forte variation, en valeur absolue, entre deux saisons lisibles qui se suivent ;
- en dessous de 3 variations, le bruit est « non estimable ».
"""

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

PLANCHER = 20
MIN_VARIATIONS = 3      # en dessous, une « plus forte variation » ne veut rien dire
SEUIL_P = 0.05          # tendance retenue si la corrélation de rang avec l'année a une valeur p sous 5 %


def variations(serie):
    """Les variations entre deux saisons lisibles qui se suivent (année N contre N - 1).
    `serie` : colonnes annee, valeur, lisible."""
    s = serie.sort_values("annee").reset_index(drop=True)
    lignes = []
    for i in range(1, len(s)):
        avant, apres = s.iloc[i - 1], s.iloc[i]
        if apres["annee"] == avant["annee"] + 1 and avant["lisible"] and apres["lisible"]:
            lignes.append({"de": int(avant["annee"]), "a": int(apres["annee"]),
                           "variation": float(apres["valeur"] - avant["valeur"])})
    return pd.DataFrame(lignes, columns=["de", "a", "variation"])


def tendance(serie, min_saisons=5):
    """Corrélation de rang entre l'année et la valeur, sur les saisons lisibles. None s'il y a trop peu de saisons."""
    s = serie[serie["lisible"]]
    if len(s) < min_saisons or s["valeur"].nunique() < 2:
        return None
    rho, p = spearmanr(s["annee"], s["valeur"])
    return {"rho": float(rho), "p": float(p), "saisons": len(s), "tendance": bool(p < SEUIL_P)}


def blocs(serie, taille=5):
    """Moyenne des saisons lisibles par blocs de `taille` années, en partant de la première année."""
    s = serie[serie["lisible"]]
    if s.empty:
        return pd.DataFrame(columns=["bloc", "moyenne", "saisons"])
    debut = int(serie["annee"].min())
    cle = (s["annee"] - debut) // taille
    g = s.groupby(cle)["valeur"]
    return pd.DataFrame({
        "bloc": [f"{debut + k * taille}-{debut + k * taille + taille - 1}" for k in g.mean().index],
        "moyenne": g.mean().to_numpy(), "saisons": g.size().to_numpy()})


def bruit(serie):
    """Le bruit d'un indicateur : estimé (plus forte et variation médiane) ou non estimable, avec la raison."""
    v = variations(serie)
    lisibles = int(serie["lisible"].sum())
    if len(v) < MIN_VARIATIONS:
        return {"statut": "non estimable", "variations": len(v), "saisons_lisibles": lisibles,
                "bruit_max": np.nan, "bruit_median": np.nan, "pire": "",
                "raison": f"{len(v)} variation(s) entre saisons lisibles qui se suivent, il en faut {MIN_VARIATIONS}"}
    i = v["variation"].abs().idxmax()
    return {"statut": "estimé", "variations": len(v), "saisons_lisibles": lisibles,
            "bruit_max": float(v["variation"].abs().max()), "bruit_median": float(v["variation"].abs().median()),
            "pire": f"{v.loc[i, 'de']}-{v.loc[i, 'a']}", "raison": ""}


def lire(valeur, reference, bruit_max):
    """Lit une nouvelle saison contre sa référence : « dans le bruit » ou « alerte » (au-delà de la plus forte variation)."""
    if np.isnan(bruit_max) or np.isnan(valeur) or np.isnan(reference):
        return "non lisible"
    return "alerte" if abs(valeur - reference) > bruit_max else "dans le bruit"
