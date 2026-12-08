"""Tests du dossier de ROI, sur des exemples faits à la main.

    python -m unittest tests.test_roi
"""

import unittest

import pandas as pd

from src.roi import baseline, modele


def parametres(**changes):
    p = {"jours_economises": 6.0, "couverts_gagnes": 0.0, "valeur_depart": 2.0, "cout_initial": 3.0,
         "cout_recurrent": 1.0, "montee": 0.5, "horizon": 5}
    p.update(changes)
    return p


class TestEcheancier(unittest.TestCase):
    def test_flux_et_cumul(self):
        e = modele.echeancier(parametres())
        # saison 1 : 0,5 × 6 de bénéfice, 3 + 1 de coûts ; ensuite 6 - 1 = 5 par saison
        self.assertEqual(list(e["flux_net"]), [-1.0, 5.0, 5.0, 5.0, 5.0])
        self.assertEqual(list(e["cumul_net"]), [-1.0, 4.0, 9.0, 14.0, 19.0])

    def test_roi_et_delai(self):
        p = parametres()
        # bénéfices 3 + 4 × 6 = 27, coûts 3 + 5 × 1 = 8
        self.assertAlmostEqual(modele.roi(p), (27 - 8) / 8)
        self.assertEqual(modele.delai_de_retour(p), 2)

    def test_jours_ajoutes_sont_un_cout(self):
        e = modele.echeancier(parametres(jours_economises=-4.0))
        self.assertEqual(list(e["couts_recurrents"]), [5.0] * 5)
        self.assertEqual(e["benefices"].sum(), 0)

    def test_departs_perdus_sont_un_cout(self):
        e = modele.echeancier(parametres(jours_economises=0.0, couverts_gagnes=-1.0, valeur_depart=3.0))
        self.assertEqual(e["couts_recurrents"].iloc[0], 1.0 + 3.0)

    def test_pas_de_retour(self):
        self.assertIsNone(modele.delai_de_retour(parametres(jours_economises=0.5)))


class TestSensibilite(unittest.TestCase):
    def test_bascule(self):
        # ROI nul quand 0,5j + 4j = 8 (coûts), soit j = 8 / 4,5 : une baisse d'environ 70 % de 6 jours
        b = modele.bascule(parametres(), "jours_economises")
        self.assertLess(b, 0)
        self.assertAlmostEqual(abs(b), 71.0, delta=1.0)

    def test_hypothese_critique_en_tete(self):
        s = modele.sensibilite(parametres())
        self.assertEqual(s["parametre"].iloc[0], "jours_economises")

    def test_scenarios_prudent_sous_optimiste(self):
        sc = modele.scenarios({"jours_economises": 6.0, "couverts_gagnes": 1.0})
        self.assertLess(modele.roi(sc["prudent"]), modele.roi(sc["central"]))
        self.assertLess(modele.roi(sc["central"]), modele.roi(sc["optimiste"]))


class TestBaseline(unittest.TestCase):
    def test_seuil_equivalent(self):
        dates = pd.date_range("2024-06-01", "2024-06-10")
        jd = pd.DataFrame({"date": dates, "departement": "67", "fwi_moyen": range(10, 20),
                           "niveau": [1] * 7 + [2] * 3})
        seuil, n = baseline.seuil_equivalent(jd, 2)
        # 3 jours « modéré » : le 3e FWI le plus haut est 17
        self.assertEqual((seuil, n), (17.0, 3))

    def test_seuil_equivalent_sans_fwi_dune_annee(self):
        # 2025 a ses niveaux mais pas de FWI (fichier manquant) : ses jours « modéré » ne comptent pas
        dates = pd.date_range("2024-06-01", "2024-06-10").append(pd.date_range("2025-06-01", "2025-06-05"))
        jd = pd.DataFrame({"date": dates, "departement": "67",
                           "fwi_moyen": list(range(10, 20)) + [float("nan")] * 5,
                           "niveau": [1] * 7 + [2] * 3 + [2] * 5})
        self.assertEqual(baseline.seuil_equivalent(jd, 2), (17.0, 3))
        self.assertEqual(baseline.annees_manquantes(jd), [2025, 2026])

    def test_plafond_couverts(self):
        feux = pd.DataFrame({"date": pd.to_datetime(["2022-07-01"] * 3 + ["2022-07-02"] * 2 + ["2022-07-03"])})
        self.assertEqual(baseline.plafond_couverts(feux, [2022], budget=2), 5)

    def test_ecarts_seulement_annees_renseignees(self):
        s = pd.DataFrame({"saison": [2020, 2021], "bdiff_renseignee": [True, False],
                          "jours_baseline": [30, 10], "jours_q4": [20, 0], "jours_au_dela_du_budget": [10, 0],
                          "couverts_baseline": [5, None], "couverts_q4": [4, None], "plafond_couverts": [9, None]})
        e = baseline.ecarts(s)
        self.assertEqual(e["jours_economises"], 10.0)     # (10 + 10) / 2 saisons
        self.assertEqual(e["couverts_gagnes"], -1.0)      # 2020 seule


class TestEtes(unittest.TestCase):
    P = {"jours_economises": 1.0, "couverts_gagnes": 0.0, "valeur_depart": 2.0, "cout_initial": 3.0,
         "cout_recurrent": 1.0, "montee": 0.5, "horizon": 5}

    def test_sans_ete_chaud_on_retrouve_le_scenario(self):
        t = modele.frequence_etes(self.P, 1.0, 35.0, frequences=(0,))
        self.assertAlmostEqual(t["roi"].iloc[0], modele.roi(self.P))

    def test_frequence_de_bascule(self):
        # coûts 8 ; bénéfices 4,5 × jours par saison : il faut 8 / 4,5 = 1,78 jour, soit f = 0,78 / 34 = 0,023
        f = modele.frequence_de_bascule(self.P, 1.0, 35.0)
        self.assertAlmostEqual(f, 0.023, places=3)

    def test_jamais_si_lete_chaud_najoute_rien(self):
        self.assertIsNone(modele.frequence_de_bascule(dict(self.P, cout_recurrent=20.0), -14.0, -14.0))

    def test_jours_mdf(self):
        jd = pd.DataFrame({"date": pd.to_datetime(["2026-07-01", "2026-07-02", "2026-07-03", "2025-07-01"]),
                           "departement": "67", "niveau": [1, 2, 3, 3]})
        self.assertEqual(baseline.jours_mdf(jd, 2, 2026), 2)


if __name__ == "__main__":
    unittest.main()
