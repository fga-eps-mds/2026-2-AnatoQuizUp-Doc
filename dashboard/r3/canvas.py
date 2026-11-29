import json
from pathlib import Path

import pandas as pd

from dashboard.r3.escopo.painel import contar_us_r3
from dashboard.r3.evm import calcular
from dashboard.r3.qualidade.painel import cobertura_quiz

RAIZ = Path(__file__).resolve().parents[2]
CONFIG = RAIZ / "dashboard" / "config"


def linha_r3_escopo(aceites):
    total, aprovadas, implementadas = contar_us_r3(aceites)
    return {
        "Release": "R3",
        "US planejadas": total,
        "US aprovadas": aprovadas,
        "US implementadas": implementadas,
    }


def linha_r3_custo():
    export = pd.read_csv(CONFIG / "evm-agil.csv")
    linha = export[export["Release"] == "R3"].dropna(subset=["SPI"])
    linha = linha.iloc[linha["Sprint"].str.lstrip("S").astype(int).argmax()]
    return {
        "PV (R$)": float(linha["PV (R$)"]),
        "EV (R$)": float(linha["EV (R$)"]),
        "AC (R$)": float(linha["AC (R$)"]),
        "SPI": round(float(linha["SPI"]), 2),
        "CPI": round(float(linha["CPI"]), 2),
        "BAC (R$)": json.loads((CONFIG / "metas.json").read_text(encoding="utf-8"))["releases"]["R3"]["orcamento"],
    }


def linha_qualidade():
    cobertura = cobertura_quiz()
    if cobertura is None:
        return {"Cobertura Quiz-Service": "indisponível: sem registro em coletas-r3/"}
    linha_linhas = next(t for t in cobertura["tipos"] if t["tipo"] == "Linhas")
    return {
        "Cobertura Quiz-Service (linhas, %)": linha_linhas["percentual"],
        "Commit": cobertura["commit"],
        "Data da execução": "28/11/2026, 14h17",
    }

def linha_release_sem_dado(release):
    orcamento = json.loads((CONFIG.parent / "config" / "metas.json").read_text(encoding="utf-8"))["releases"][release].get("orcamento")
    motivo = "—"
    return {
        "Release": release,
        "US planejadas": motivo,
        "US aprovadas": motivo,
        "US implementadas": motivo,
        "PV (R$)": motivo,
        "EV (R$)": motivo,
        "AC (R$)": motivo,
        "SPI": motivo,
        "CPI": motivo,
        "BAC (R$)": orcamento,
    }
