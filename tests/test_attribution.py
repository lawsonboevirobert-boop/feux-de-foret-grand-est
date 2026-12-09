"""Tests des points de comparaison du plan d'attribution, sur des données faites à la main.

    python -m unittest tests.test_attribution
"""

import unittest

import pandas as pd

from src.attribution import comparabilite


def fwi_fabrique():
    """2006-2018, mars à octobre : FWI à 5, sauf en juillet où il monte de 21 (le 1er) à 51 (le 31).
    Seuil recalé pour 20 jours : 32 (le 12 juillet), donc 19 jours au-dessus, du 13 au 31 juillet."""
    dates = pd.date_range("2006-03-01", "2018-10-31")
    dates = dates[dates.month.isin(range(3, 11))]
    return pd.Series([20.0 + d.day if d.month == 7 else 5.0 for d in dates], index=dates)


class TestJoursJusteSous(unittest.TestCase):
    def test_les_plus_hauts_sans_depasser_le_seuil(self):
        jours = comparabilite.jours_juste_sous(fwi_fabrique(), [2017], n=3)
        # le seuil (32) est atteint le 12 juillet : les 3 jours juste sous sont le 12, le 11 et le 10
        self.assertEqual(list(jours.day), [10, 11, 12])
        self.assertTrue((jours.month == 7).all())


class TestPartUnHectare(unittest.TestCase):
    def test_part_et_volume(self):
        feux = pd.DataFrame({"date": pd.to_datetime(["2017-07-20", "2017-07-20", "2017-07-21"]),
                             "surface_parcourue_ha": [0.5, 2.0, 1.0]})
        r = comparabilite.part_un_hectare(feux, pd.to_datetime(["2017-07-20", "2017-07-21"]), "test")
        self.assertEqual((r["departs"], r["departs_1ha"]), (3, 2))
        self.assertAlmostEqual(r["part_1ha"], 2 / 3)


class TestDepartements(unittest.TestCase):
    def test_critere(self):
        annees = [2008, 2009, 2014, 2015, 2016]
        sis = pd.DataFrame({
            "annee": annees * 3,
            "departement": ["67"] * 5 + ["68"] * 5 + ["57"] * 5,
            "feux_vegetation": [1, 3, 2, 5, 4] + [10, 30, 20, 50, 40] + [5, 4, 3, 2, 1]})
        dates = pd.date_range("2010-03-01", periods=20)
        jd = pd.DataFrame({"date": list(dates) * 3, "departement": ["67"] * 20 + ["68"] * 20 + ["57"] * 20,
                           "fwi_moyen": list(range(20)) + list(range(20)) + list(range(20))[::-1]})
        t = comparabilite.departements(sis, jd).set_index("departement")
        self.assertTrue(t.loc["68", "retenu"])       # même sens chaque année, même FWI
        self.assertFalse(t.loc["57", "retenu"])      # sens opposé
        self.assertEqual(t.loc["68", "meme_sens"], 4)


if __name__ == "__main__":
    unittest.main()
