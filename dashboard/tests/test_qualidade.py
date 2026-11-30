import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from dashboard.r3.qualidade import defeitos, painel


class QualidadeTests(unittest.TestCase):
    def test_nao_usa_capturas_de_issues_do_doc_como_dados_dos_servicos(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            for pasta in defeitos.REPOSITORIOS_E1.values():
                diretorio = root / pasta
                diretorio.mkdir()
                (diretorio / "GitHub_API-Issues-AnatoQuizUp-Doc-11-27-2026.json").touch()

            with patch.object(defeitos, "PASTA_ISSUES", root):
                faltantes = defeitos.capturas_issues_faltantes()

        self.assertEqual(faltantes, list(defeitos.REPOSITORIOS_E1))

    def test_prs_pendentes_nao_entram_na_contagem_confirmada(self):
        resumo = defeitos.resumo()
        self.assertEqual(int(resumo["defeito_produto"].sum()), 5)
        self.assertEqual(int(resumo["pendente_confirmacao"].sum()), 2)
        self.assertNotIn(29, defeitos.prs_de_defeito()["pr"].tolist())
        self.assertNotIn(53, defeitos.prs_de_defeito()["pr"].tolist())

    def test_sonar_usa_captura_mais_recente_e_meta_aprovada(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            sonar = root / "sonar" / "web"
            sonar.mkdir(parents=True)
            hierarquia = root / "qrapids.csv"
            hierarquia.write_text(
                "metrica,medida,fator,aspecto,caracteristica,subcaracteristica\n"
                "coverage,Cobertura,Testabilidade,Indisponível,Manutenibilidade,Testabilidade\n"
                "complexity,Complexidade,Analisabilidade,Indisponível,Manutenibilidade,Analisabilidade\n",
                encoding="utf-8",
            )
            for nome, timestamp, coverage in [
                ("old.json", "2026-11-25T10:00:00+00:00", "80.0"),
                ("new.json", "2026-11-27T10:00:00+00:00", "95.0"),
            ]:
                (sonar / f"fga-eps-mds-{nome}").write_text(
                    json.dumps({
                        "timestamp": timestamp,
                        "commit": nome,
                        "project_measures": [
                            {"metric": "coverage", "value": coverage},
                            {"metric": "complexity", "value": "12"},
                        ],
                    }),
                    encoding="utf-8",
                )

            with (
                patch.object(painel, "SONAR_PASTA", root / "sonar"),
                patch.object(painel, "QRAPIDS", hierarquia),
            ):
                resultado = painel.sonar_metricas(90)

        coverage = resultado[resultado["metrica"] == "coverage"].iloc[0]
        complexity = resultado[resultado["metrica"] == "complexity"].iloc[0]
        self.assertEqual(coverage["valor"], "95.0")
        self.assertEqual(coverage["meta"], "90% (R3)")
        self.assertEqual(coverage["status"], "Meta atingida")
        self.assertEqual(coverage["contribuicao"], "A favor (+5.0 p.p.)")
        self.assertNotIn("aspecto", resultado.columns)
        self.assertEqual(complexity["meta"], "—")
        self.assertEqual(complexity["status"], "Sem meta aprovada")


if __name__ == "__main__":
    unittest.main()
