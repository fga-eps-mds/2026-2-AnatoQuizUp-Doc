import json
import tempfile
import unittest
from pathlib import Path

from dashboard.r3.ci import ler_ci


class LeitorCITests(unittest.TestCase):
    def test_conta_runs_unicos_e_explica_tentativas_iniciais_ausentes(self):
        runs = [
            {
                "id": 101, "run_attempt": 1, "name": "CI - API",
                "event": "pull_request", "conclusion": "failure",
            },
            {
                "id": 101, "run_attempt": 2, "name": "CI - API",
                "event": "pull_request", "conclusion": "success",
            },
            {
                "id": 102, "run_attempt": 2, "name": "CI - API",
                "event": "push", "head_branch": "main", "conclusion": "failure",
            },
            {
                "id": 103, "run_attempt": 1, "name": "CD - Homolog",
                "event": "workflow_run", "head_branch": "main", "conclusion": "success",
            },
            {
                "id": 104, "run_attempt": 1, "name": "CI - API",
                "event": "pull_request", "conclusion": "cancelled",
            },
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            pasta = Path(temp_dir)
            captura = pasta / (
                "GitHub_API-Runs-fga-eps-mds-2026-2-AnatoQuizUp-BFF-"
                "11-27-2026-16-38-07.json"
            )
            captura.write_text(json.dumps({"workflow_runs": runs}), encoding="utf-8")

            resumo = ler_ci.resumir(pasta)

        self.assertEqual(resumo["execucoes"], 4)
        self.assertEqual(resumo["reexecucoes"], 2)
        self.assertEqual(resumo["sem_dado_1a_tentativa"], 1)
        self.assertEqual(resumo["quebras"], 1)
        self.assertEqual(resumo["sucessos"], 1)
        self.assertEqual(resumo["cancelados"], 1)
        self.assertEqual(resumo["taxa_sucesso_%"], 50.0)
        self.assertEqual(resumo["ci_main_execucoes"], 1)
        self.assertEqual(resumo["ci_main_sem_1a_tentativa"], 1)
        self.assertEqual(resumo["ci_main_taxa_%"], None)
        self.assertEqual(resumo["pr_execucoes"], 2)

        workflows = {item["workflow"]: item for item in resumo["detalhe_workflows"]}
        self.assertEqual(workflows["CI - API"]["execucoes"], 3)
        self.assertEqual(workflows["CI - API"]["reexecucoes"], 2)
        self.assertEqual(workflows["CI - API"]["sem_dado_1a_tentativa"], 1)
        self.assertEqual(workflows["CD - Homolog"]["execucoes"], 1)

    def test_rejeita_run_sem_id(self):
        with self.assertRaisesRegex(ValueError, "sem id"):
            ler_ci._agrupar_runs([{"run_attempt": 1}])


if __name__ == "__main__":
    unittest.main()
