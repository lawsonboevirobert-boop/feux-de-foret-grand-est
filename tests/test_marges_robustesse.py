"""Tests de la robustesse du KPI principal, sur un FWI et des feux fabriqués à la main.

    python -m unittest tests.test_marges_robustesse
"""

import unittest

import pandas as pd

from src.marges import robustesse


def fwi_fabrique():
    """2006-2018, mars à octobre : FWI à 5, sauf en juillet où il monte de 21 (le 1er) à 51 (le 31).
    Avec 20 jours de budget, le seuil recalé tombe sur le 12 juillet (32), et les jours au-dessus vont du 13 au 31 : 19 jours."""
    dates = pd.date_range("2006-03-01", "2018-10-31")
    dates = dates[dates.month.isin(range(3, 11))]
    valeurs = [20.0 + d.day if d.month == 7 else 5.0 for d in dates]
    return pd.Series(valeurs, index=dates)


def feux_fabriques():
    # chaque saison de test : un feu le 20 juillet (couvert), un le 1er avril (pas couvert)
    dates = [f"{a}-07-20" for a in (2017, 2018)] + [f"{a}-04-01" for a in (2017, 2018)]
    return pd.DataFrame({"date": pd.to_datetime(dates), "departement": ["67", "88", "67", "88"]})


class TestJours(unittest.TestCase):
    def test_seulement_les_saisons_jugees(self):
        self.assertEqual(robustesse.jours_de_saisons([2020, 2022]), 2 * 245)   # mars à octobre : 245 jours
        self.assertEqual(robustesse.jours_de_saisons([2020]), 245)


class TestJuger(unittest.TestCase):
    def setUp(self):
        self.r = robustesse.juger(fwi_fabrique(), feux_fabriques(), test=[2017, 2018])

    def test_jours_et_couverts(self):
        self.assertEqual(self.r["jours"], 2 * 19)
        self.assertEqual((self.r["couverts"], self.r["departs"]), (2, 4))

    def test_gain_sur_le_hasard(self):
        # la moitié des départs couverts avec 38 jours sur 490 : un gain de 0,5 / (38 / 490)
        self.assertAlmostEqual(self.r["gain"], 0.5 / (38 / 490))


class TestParSaison(unittest.TestCase):
    def test_une_ligne_par_saison(self):
        s = robustesse.par_saison(fwi_fabrique(), feux_fabriques(), test=[2017, 2018])
        self.assertEqual(list(s["saison"]), [2017, 2018])
        self.assertEqual(list(s["jours"]), [19, 19])
        self.assertEqual(list(s["couverts"]), [1, 1])


class TestSensibilite(unittest.TestCase):
    def test_bat_le_hasard(self):
        s = robustesse.sensibilite({"tout": (fwi_fabrique(), feux_fabriques(), {"test": [2017, 2018]})})
        self.assertEqual(list(s["variante"]), ["tout"])
        self.assertIn("bat_le_hasard", s.columns)


if __name__ == "__main__":
    unittest.main()
