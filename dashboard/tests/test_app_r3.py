import unittest
from datetime import date
from pathlib import Path
import sys

from streamlit.testing.v1 import AppTest


REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "dashboard"))

from r3.paineis_gestao import estimar_horas_retrospectivas


class DashboardR3Test(unittest.TestCase):
    def test_estimativas_retrospectivas_de_r1_e_r2(self):
        r1 = estimar_horas_retrospectivas(
            date(2026, 8, 17), date(2026, 9, 27), 11, 7,
        )
        r2 = estimar_horas_retrospectivas(
            date(2026, 9, 28), date(2026, 10, 25), 10, 7,
        )
        self.assertEqual(462.0, r1)
        self.assertEqual(280.0, r2)
        self.assertAlmostEqual(11637.78, r1 * 25.19, places=2)
        self.assertAlmostEqual(7053.20, r2 * 25.19, places=2)

    def test_dashboard_r3_abre_sem_excecoes(self):
        app = AppTest.from_file(
            str(REPO / "dashboard" / "app_r3.py"),
            default_timeout=30,
        ).run()
        self.assertEqual([], list(app.exception))


if __name__ == "__main__":
    unittest.main()
