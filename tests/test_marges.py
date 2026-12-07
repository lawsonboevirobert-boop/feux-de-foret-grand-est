"""Tests des marges d'erreur, sur de petits exemples faits à la main.

    python -m unittest tests.test_marges
"""

import unittest

import pandas as pd

from src.marges import calcul


class TestWilson(unittest.TestCase):
    def test_valeur_connue(self):
        bas, haut = calcul.wilson(23, 123)
        self.assertAlmostEqual(bas, 0.1278, places=3)
        self.assertAlmostEqual(haut, 0.2647, places=3)

    def test_contient_la_part(self):
        bas, haut = calcul.wilson(3, 11)
        self.assertTrue(bas < 3 / 11 < haut)


class TestBootstrap(unittest.TestCase):
    def test_tout_couvert(self):
        dates = pd.to_datetime(["2023-07-01", "2023-07-01", "2023-08-01"])
        self.assertEqual(calcul.bootstrap_part(dates, [True, True, True], tirages=200), (1.0, 1.0))

    def test_reproductible(self):
        dates = pd.to_datetime(["2023-07-0%d" % i for i in range(1, 9)])
        couvert = [True, False, True, False, False, True, False, False]
        self.assertEqual(calcul.bootstrap_part(dates, couvert, tirages=500), calcul.bootstrap_part(dates, couvert, tirages=500))

    def test_jours_entiers(self):
        # deux départs le même jour comptent ensemble : un seul jour couvert, mais deux départs
        s, n = calcul.par_jour(pd.to_datetime(["2023-07-01", "2023-07-01", "2023-07-02"]), [1, 1, 0])
        self.assertEqual(list(s), [2, 0])
        self.assertEqual(list(n), [2, 1])

    def test_ecart_regles_identiques(self):
        dates = pd.to_datetime(["2023-07-01", "2023-07-02", "2023-07-03"])
        bas, haut, p20 = calcul.bootstrap_ecart(dates, [1, 0, 1], [1, 0, 1], tirages=200)
        self.assertEqual((bas, haut, p20), (0.0, 0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
