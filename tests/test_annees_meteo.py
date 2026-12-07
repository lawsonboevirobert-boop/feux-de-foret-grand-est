"""Tests de 2026 vue par la Météo des forêts, sur de petites tables faites à la main.

    python -m unittest tests.test_annees_meteo
"""

import unittest

import pandas as pd

from src.annees import meteo_des_forets as mdf


class TestJours(unittest.TestCase):
    def test_fenetre_commune(self):
        t = pd.DataFrame({"date": pd.to_datetime(["2026-05-29", "2026-06-04", "2026-07-01", "2026-09-30", "2026-10-02"]),
                          "departement": ["67"] * 5, "niveau": [3, 2, 1, 3, 2]})
        j = mdf.jours_par_annee(t).iloc[0]
        self.assertEqual(j["modere_ou_plus"], 2)   # 29/05 et 02/10 sont hors de la fenêtre 4 juin - 30 septembre
        self.assertEqual(j["eleve_ou_plus"], 1)


class TestFwi(unittest.TestCase):
    def test_medianes_et_rang(self):
        dates = pd.to_datetime(["2026-07-01", "2026-07-02", "2026-07-03", "2026-07-04"])
        m = pd.DataFrame({"date": dates, "departement": ["67"] * 4, "niveau": [1, 1, 2, 3]})
        jd = pd.DataFrame({"date": dates, "departement": ["67"] * 4, "fwi_moyen": [5.0, 7.0, 30.0, 45.0]})
        medianes, rangs = mdf.fwi_par_niveau(m, jd)
        self.assertEqual(medianes.set_index("niveau").loc[1, "median"], 6.0)
        self.assertAlmostEqual(rangs[2026], 0.9486832980505138)

    def test_annee_a_un_seul_niveau_pas_de_rang(self):
        dates = pd.to_datetime(["2024-07-01", "2024-07-02"])
        m = pd.DataFrame({"date": dates, "departement": ["67"] * 2, "niveau": [1, 1]})
        jd = pd.DataFrame({"date": dates, "departement": ["67"] * 2, "fwi_moyen": [2.0, 3.0]})
        self.assertIsNone(mdf.fwi_par_niveau(m, jd)[1][2024])   # comme 2024 : que des jours « faible »


class TestJ2(unittest.TestCase):
    def test_meme_jour_vise(self):
        # le bulletin du 01/07 annonce le 03/07 en J2 ; celui du 02/07 annonce le 03/07 en J1
        b = pd.DataFrame({"emis": pd.to_datetime(["2026-07-01", "2026-07-02", "2026-07-03"]), "departement": ["67"] * 3,
                          "niveau_j1": ["1", "2", "1"], "niveau_j2": ["2", "1", "1"]})
        r = mdf.fiabilite_j2(b).iloc[0]
        self.assertEqual(r["jours"], 2)                       # 03/07 et 04/07
        self.assertEqual(r["modere_ou_plus_en_j1"], 1)        # 03/07 : modéré en J1
        self.assertEqual(r["deja_annonces_en_j2"], 1)         # et déjà annoncé modéré deux jours avant
        self.assertEqual(r["annonces_en_j2_non_confirmes"], 0)


if __name__ == "__main__":
    unittest.main()
