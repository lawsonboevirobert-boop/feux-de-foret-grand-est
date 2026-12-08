"""Tests de la référence, du bruit et du seuil d'alerte, sur de petites séries faites à la main.

    python -m unittest tests.test_bruit
"""

import math
import unittest

import pandas as pd

from src.bruit import calcul, series


def serie(valeurs, lisibles=None, debut=2020):
    annees = list(range(debut, debut + len(valeurs)))
    lisibles = lisibles if lisibles is not None else [True] * len(valeurs)
    return pd.DataFrame({"annee": annees, "valeur": valeurs, "lisible": lisibles})


class TestVariations(unittest.TestCase):
    def test_saisons_qui_se_suivent(self):
        v = calcul.variations(serie([0.10, 0.30, 0.20]))
        self.assertEqual(list(v["de"]), [2020, 2021])
        self.assertAlmostEqual(v["variation"].iloc[0], 0.20)
        self.assertAlmostEqual(v["variation"].iloc[1], -0.10)

    def test_saison_illisible_coupe_la_paire(self):
        # 2021 sous le plancher : ni 2020-2021 ni 2021-2022 ne comptent, et 2020-2022 n'est pas « d'une année à l'autre »
        v = calcul.variations(serie([0.10, 0.90, 0.20, 0.25], [True, False, True, True]))
        self.assertEqual(list(zip(v["de"], v["a"])), [(2022, 2023)])


class TestBruit(unittest.TestCase):
    def test_plus_forte_variation(self):
        b = calcul.bruit(serie([10, 14, 4, 9]))
        self.assertEqual(b["statut"], "estimé")
        self.assertEqual(b["bruit_max"], 10)
        self.assertEqual(b["pire"], "2021-2022")
        self.assertEqual(b["bruit_median"], 5)

    def test_non_estimable_sous_trois_variations(self):
        b = calcul.bruit(serie([10, 14, 4]))
        self.assertEqual(b["statut"], "non estimable")
        self.assertTrue(math.isnan(b["bruit_max"]))
        self.assertIn("2 variation", b["raison"])


class TestTendance(unittest.TestCase):
    def test_hausse_reguliere(self):
        t = calcul.tendance(serie(list(range(10)), debut=2006))
        self.assertTrue(t["tendance"])
        self.assertAlmostEqual(t["rho"], 1.0)

    def test_trop_peu_de_saisons(self):
        self.assertIsNone(calcul.tendance(serie([1, 2, 3, 4])))

    def test_blocs_de_cinq_ans(self):
        b = calcul.blocs(serie([1] * 5 + [3] * 5, debut=2006))
        self.assertEqual(list(b["bloc"]), ["2006-2010", "2011-2015"])
        self.assertEqual(list(b["moyenne"]), [1, 3])


class TestLire(unittest.TestCase):
    def test_dans_le_bruit_ou_alerte(self):
        self.assertEqual(calcul.lire(0.30, 0.20, 0.15), "dans le bruit")
        self.assertEqual(calcul.lire(0.40, 0.20, 0.15), "alerte")
        # la plus forte variation déjà vue ne déclenche pas : il faut aller au-delà
        self.assertEqual(calcul.lire(0.35, 0.20, 0.15), "dans le bruit")

    def test_sans_bruit(self):
        self.assertEqual(calcul.lire(0.30, 0.20, float("nan")), "non lisible")


class TestSeries(unittest.TestCase):
    def test_taux_et_plancher(self):
        num = pd.Series({2020: 5, 2021: 1})
        den = pd.Series({2020: 20, 2021: 4})
        s = series.taux([2020, 2021, 2022], num, den)
        self.assertEqual(list(s["lisible"]), [True, False, False])
        self.assertAlmostEqual(s["valeur"].iloc[0], 0.25)
        self.assertTrue(math.isnan(s["valeur"].iloc[2]))   # aucune donnée : pas un 0

    def test_jours_par_saison(self):
        jours = pd.to_datetime(["2020-07-01", "2020-07-02", "2022-08-01"])
        s = series.jours_par_saison(jours, [2020, 2021, 2022])
        self.assertEqual(list(s["valeur"]), [2, 0, 1])

    def test_precision(self):
        jours = pd.to_datetime(["2020-07-01", "2020-07-02"])
        feux = pd.DataFrame({"date": pd.to_datetime(["2020-07-02", "2020-07-02", "2020-09-01"])})
        s = series.precision(feux, jours, [2020])
        self.assertEqual((s["numerateur"].iloc[0], s["denominateur"].iloc[0]), (1, 2))


class TestSaisonsAvecFwi(unittest.TestCase):
    def test_saison_sans_fichier_fwi_pas_lue(self):
        # une machine sans le FWI 2026 : 2026 n'a que des valeurs vides, elle ne doit pas sortir à 0 jour
        dates = pd.date_range("2025-03-01", "2026-10-31", freq="D")
        fwi = pd.Series(30.0, index=dates)
        fwi[fwi.index.year == 2026] = float("nan")
        self.assertEqual(series.saisons_avec_fwi(fwi, [2025, 2026]), [2025])

    def test_saison_avec_fwi_lue(self):
        dates = pd.date_range("2026-03-01", "2026-08-31", freq="D")
        self.assertEqual(series.saisons_avec_fwi(pd.Series(30.0, index=dates), [2025, 2026]), [2026])


if __name__ == "__main__":
    unittest.main()
