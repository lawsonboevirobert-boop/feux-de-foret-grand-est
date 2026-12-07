"""Tests de la comparaison des années, sur de petites tables faites à la main.

    python -m unittest tests.test_annees
"""

import unittest

import pandas as pd

from src.annees import comparaison


def jours():
    dates = pd.to_datetime(["2020-07-01", "2020-07-01", "2021-07-01", "2021-07-01", "2022-07-01", "2022-07-01"])
    return pd.DataFrame({
        "date": dates,
        "departement": ["67", "88"] * 3,
        "statut_bdiff": ["renseigné", "non renseigné", "renseigné", "renseigné", "non renseigné", "non renseigné"],
        "fwi_moyen": [30.0, 10.0, 5.0, 5.0, 20.0, 20.0],
    })


def foret():
    return pd.DataFrame({"departement": ["67", "88"], "surface_foret_ha": [300.0, 100.0]})


class TestFwi(unittest.TestCase):
    def test_pondere_par_la_foret(self):
        fwi = comparaison.fwi_grand_est(jours(), foret())
        self.assertAlmostEqual(fwi[pd.Timestamp("2020-07-01")], (30 * 300 + 10 * 100) / 400)


class TestTable(unittest.TestCase):
    def setUp(self):
        feux = pd.DataFrame({"date": pd.to_datetime(["2020-07-01", "2020-08-01", "2021-07-01"])})
        sis = pd.DataFrame({"annee": [2020, 2020, 2021, 2022], "departement": ["67", "88", "67", "67"],
                            "feux_vegetation": [10.0, 5.0, None, 7.0]})
        fwi = comparaison.fwi_grand_est(jours(), foret())
        self.t = comparaison.table_annees(feux, jours(), sis, fwi, [2020, 2021, 2022]).set_index("annee")

    def test_departements_renseignes(self):
        self.assertEqual(self.t.loc[2020, "departements_renseignes"], 1)
        self.assertEqual(self.t.loc[2021, "departements_renseignes"], 2)

    def test_annee_sans_saisie_vide_pas_zero(self):
        self.assertTrue(pd.isna(self.t.loc[2022, "feux_bdiff"]))  # aucun département renseigné (P1)
        self.assertEqual(self.t.loc[2020, "feux_bdiff"], 2)

    def test_sis_sans_detail_vide_pas_zero(self):
        self.assertTrue(pd.isna(self.t.loc[2021, "feux_vegetation_sis"]))  # comme 2010-2013 (S2)
        self.assertEqual(self.t.loc[2020, "feux_vegetation_sis"], 15)
        self.assertEqual(self.t.loc[2020, "feux_vegetation_sis_67"], 10)

    def test_jours_au_dessus_du_seuil(self):
        self.assertEqual(self.t.loc[2020, "jours_fwi_au_dessus_du_seuil"], 1)   # 25 > 23,04
        self.assertEqual(self.t.loc[2021, "jours_fwi_au_dessus_du_seuil"], 0)

    def test_mars_aout_pour_comparer_2026(self):
        self.assertAlmostEqual(self.t.loc[2020, "fwi_moyen_mars_aout"], 25.0)   # juillet compte
        self.assertEqual(self.t.loc[2020, "jours_au_dessus_mars_aout"], 1)


class TestCorrelations(unittest.TestCase):
    def test_seulement_les_annees_completes(self):
        table = pd.DataFrame({"fwi_moyen": [1.0, 2.0, 3.0, 4.0], "jours_fwi_au_dessus_du_seuil": [0, 1, 2, 3],
                              "feux_vegetation_sis": [10.0, 20.0, None, 40.0], "feux_vegetation_sis_67": [1.0, 2.0, 3.0, 4.0]})
        c = comparaison.correlations(table)
        self.assertEqual(c["annees"], 3)
        self.assertAlmostEqual(c["fwi_moyen"], 1.0)


if __name__ == "__main__":
    unittest.main()
