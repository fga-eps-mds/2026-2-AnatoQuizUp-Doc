import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


REPO = Path(__file__).resolve().parents[2]


class DashboardR3Test(unittest.TestCase):
    def test_dashboard_r3_abre_sem_excecoes(self):
        app = AppTest.from_file(
            str(REPO / "dashboard" / "app_r3.py"),
            default_timeout=30,
        ).run()
        self.assertEqual([], list(app.exception))


if __name__ == "__main__":
    unittest.main()
