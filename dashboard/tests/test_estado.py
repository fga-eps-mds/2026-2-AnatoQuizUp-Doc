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

    def test_lacunas_aparecem_como_indisponiveis_e_com_motivo(self):
        t = tabela_estado()
        lacunas = t[t["Estado"] == "Indisponível"]
        self.assertFalse(lacunas.empty)
        self.assertTrue((lacunas["Medida"].astype(str).str.contains(": ")).all())
        self.assertFalse(t["Estado"].isin([
            "Não medido", "Não disponível pela API", "Não realizado",
            "Não calculado", "Parcial", "Provisória", "Proxy por PR",
        ]).any())


if __name__ == "__main__":
    unittest.main()
