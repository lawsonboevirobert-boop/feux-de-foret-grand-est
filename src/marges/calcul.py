"""Deux façons de donner une marge d'erreur à une part, à 95 %.

- l'intervalle de Wilson : la marge classique d'une proportion, si chaque départ était indépendant des autres ;
- le bootstrap par jour : on retire au hasard des jours entiers (avec remise) et on recalcule la part. Les départs
  d'un même jour partagent la même météo et le même renfort : ils ne sont pas indépendants, et cette marge-là
  le prend en compte. C'est elle qu'on retient quand les deux diffèrent.
"""

import numpy as np
import pandas as pd

Z = 1.96            # 95 %
TIRAGES = 10_000
GRAINE = 2026       # fixe : relancer donne exactement les mêmes bornes


def wilson(k, n, z=Z):
    """Intervalle de Wilson pour k succès sur n."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    demi = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (float(centre - demi), float(centre + demi))


def par_jour(dates, compte):
    """Somme de `compte` et nombre de départs, jour par jour."""
    t = pd.DataFrame({"date": pd.DatetimeIndex(dates), "c": np.asarray(compte, dtype=float)})
    g = t.groupby("date")["c"].agg(["sum", "count"])
    return g["sum"].to_numpy(), g["count"].to_numpy()


def bootstrap_part(dates, couvert, tirages=TIRAGES, graine=GRAINE):
    """Bornes à 95 % de la part des départs « couverts », en tirant des jours entiers."""
    s, n = par_jour(dates, couvert)
    rng = np.random.default_rng(graine)
    idx = rng.integers(0, len(s), (tirages, len(s)))
    parts = s[idx].sum(axis=1) / n[idx].sum(axis=1)
    return tuple(float(x) for x in np.percentile(parts, [2.5, 97.5]))


def bootstrap_ecart(dates, couvert_a, couvert_b, tirages=TIRAGES, graine=GRAINE):
    """Bornes à 95 % de l'écart relatif (b - a) / a entre deux règles jugées sur les mêmes départs,
    et la part des tirages où b fait au moins 20 % de mieux que a."""
    t = pd.DataFrame({"date": pd.DatetimeIndex(dates), "a": np.asarray(couvert_a, dtype=float),
                      "b": np.asarray(couvert_b, dtype=float)})
    g = t.groupby("date")[["a", "b"]].sum()
    a, b = g["a"].to_numpy(), g["b"].to_numpy()
    rng = np.random.default_rng(graine)
    idx = rng.integers(0, len(g), (tirages, len(g)))
    ra, rb = a[idx].sum(axis=1), b[idx].sum(axis=1)
    ecarts = (rb - ra) / np.maximum(ra, 1)
    bas, haut = np.percentile(ecarts, [2.5, 97.5])
    return float(bas), float(haut), float((ecarts >= 0.20).mean())
