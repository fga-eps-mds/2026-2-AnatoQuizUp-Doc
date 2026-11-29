import unittest

from dashboard.r3.estado import tabela_estado


class EstadoTests(unittest.TestCase):
    def test_tabela_tem_colunas_e_estado_preenchido(self):
        t = tabela_estado()
        self.assertFalse(t.empty)
        self.assertEqual(list(t.columns), ["Indicador", "Estado", "Medida", "Evidência"])
        self.assertTrue(t["Estado"].notna().all())
        self.assertTrue((t["Medida"].astype(str).str.len() > 0).all())

    def test_jest_medido_aparece_como_medido(self):
        t = tabela_estado()
        linha = t[t["Indicador"] == "Jest completo — Quiz-Service"]
        self.assertEqual(linha["Estado"].iloc[0], "Medido")


if __name__ == "__main__":
    unittest.main()
