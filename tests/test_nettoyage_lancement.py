"""Tests du lancement du nettoyage sous Windows : l'affichage en UTF-8 et le choix de l'export BDIFF (#99).

    python -m unittest discover -s tests -t .
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from src.nettoyage.__main__ import lire_arguments
from src.nettoyage.commun import sortie_utf8
from src.qualite.__main__ import trouver_csv


class TestSortieUtf8(unittest.TestCase):
    def test_console_cp1252_ne_plante_plus(self):
        # comme une console Windows qui n'est pas en UTF-8
        flux = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
        with self.assertRaises(UnicodeEncodeError):
            flux.write("forêt ≤ surface")
        sortie_utf8(flux)
        flux.write("forêt ≤ surface")
        flux.flush()
        self.assertEqual(flux.buffer.getvalue().decode("utf-8"), "forêt ≤ surface")

    def test_deja_en_utf8_inchange(self):
        flux = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        sortie_utf8(flux)
        self.assertEqual(flux.encoding, "utf-8")

    def test_flux_sans_reconfigure_ignore(self):
        sortie_utf8(io.StringIO())  # par ex. une sortie capturée par un test : rien à faire, pas d'erreur


class TestChoixBdiff(unittest.TestCase):
    def test_sans_option_le_seul_export(self):
        self.assertIsNone(lire_arguments([]).bdiff)

    def test_option_bdiff(self):
        with tempfile.TemporaryDirectory() as d:
            export = Path(d) / "bdiff_grand_est.csv"
            export.touch()
            self.assertEqual(lire_arguments(["--bdiff", str(export)]).bdiff, export)

    def test_option_bdiff_fichier_absent(self):
        with contextlib.redirect_stderr(io.StringIO()) as erreurs, self.assertRaises(SystemExit):
            lire_arguments(["--bdiff", "pas/de/fichier.csv"])
        self.assertIn("introuvable", erreurs.getvalue())

    def test_plusieurs_exports_le_message_donne_l_option(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "bdiff_grand_est.csv").touch()
            (Path(d) / "bdiff_67_ancien.csv").touch()
            with self.assertRaises(SystemExit) as arret:
                trouver_csv(Path(d))
        self.assertIn("python -m src.nettoyage --bdiff", str(arret.exception.code))


if __name__ == "__main__":
    unittest.main()
