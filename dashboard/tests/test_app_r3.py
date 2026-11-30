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

        tabelas = [elemento.value for elemento in app.dataframe]
        evm = next(t for t in tabelas if {"BAC", "PV", "EV", "AC", "Método"} <= set(t.columns))
        self.assertAlmostEqual(19113.96, float(evm.loc["R3", "PV"]), places=2)
        self.assertAlmostEqual(19676.14, float(evm.loc["R3", "EV"]), places=2)
        self.assertAlmostEqual(9483.69, float(evm.loc["R3", "AC"]), places=2)

        capacidade = next(
            t for t in tabelas if "Capacidade realizada aproximada (h)" in t.columns
        )
        realizada_r3 = capacidade.loc[
            capacidade["Release"] == "R3", "Capacidade realizada aproximada (h)"
        ].iloc[0]
        self.assertAlmostEqual(376.5, float(realizada_r3), places=2)

        canvas = next(
            t for t in tabelas
            if {"US planejadas", "PV (R$)", "Cobertura Quiz-Service (linhas, %)"} <= set(t.columns)
        )
        self.assertNotEqual("-", canvas.loc[canvas["Release"] == "R1", "PV (R$)"].iloc[0])
        self.assertNotEqual("-", canvas.loc[canvas["Release"] == "R2", "AC (R$)"].iloc[0])

        ci_main = next(t for t in tabelas if "CD main: taxa (%)" in t.columns)
        taxa_chatbot = ci_main.loc[
            ci_main["Repositório"] == "ChatbotOSCE", "CD main: taxa (%)"
        ].iloc[0]
        self.assertEqual("Indisponível", taxa_chatbot)


if __name__ == "__main__":
    unittest.main()
