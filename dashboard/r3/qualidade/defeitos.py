"""Classificação de PRs de correção (E1) por repositório.

A classificação é julgamento humano registrado em
dashboard/config/defeitos_revisados.csv. Este módulo só lê e totaliza.

Categorias:
- defeito_produto: correção de comportamento percebido pelo usuário, em código de runtime.
- melhoria_produto: proteção ou funcionalidade nova em runtime, sem correção de defeito.
- devops: sem alteração de runtime (CI, Sonar, dependências, homologação).
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
ARQUIVO = RAIZ / "dashboard" / "config" / "defeitos_revisados.csv"
CATEGORIAS = ["defeito_produto", "melhoria_produto", "devops"]


def carregar() -> pd.DataFrame | None:
    if not ARQUIVO.exists():
        return None
    df = pd.read_csv(ARQUIVO, dtype={"pr": "Int64"})
    invalidas = set(df["categoria"]) - set(CATEGORIAS)
    if invalidas:
        raise ValueError(f"Categorias inválidas no CSV: {sorted(invalidas)}")
    return df


def resumo() -> pd.DataFrame:
    df = carregar()
    if df is None or df.empty:
        return pd.DataFrame(columns=["repositorio"] + CATEGORIAS + ["total"])
    tabela = (
        df.groupby(["repositorio", "categoria"]).size().unstack(fill_value=0)
        .reindex(columns=CATEGORIAS, fill_value=0)
    )
    tabela["total"] = tabela.sum(axis=1)
    return tabela.reset_index()


def prs_de_defeito() -> pd.DataFrame:
    df = carregar()
    if df is None:
        return pd.DataFrame()
    return df[df["categoria"] == "defeito_produto"].sort_values(["repositorio", "data_merge"])


if __name__ == "__main__":
    print(resumo().to_string(index=False))