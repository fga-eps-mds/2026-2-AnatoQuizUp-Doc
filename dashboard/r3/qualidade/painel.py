"""Painel de qualidade do R3 (E4).

Lê apenas fontes da R3: coletas-r3/ e dashboard/config/qrapids.csv.
Não lê analytics-raw-data/, que é usado pelo R2.
"""
import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
REGISTRO_JEST = RAIZ / "coletas-r3" / "jest" / "Quiz-Service" / "jest-coverage-Quiz-Service-11-28-2026-14-17-30.json"
QRAPIDS = RAIZ / "dashboard" / "config" / "qrapids.csv"

TIPOS = {"lines": "Linhas", "statements": "Instruções", "functions": "Funções", "branches": "Ramificações"}


def cobertura_quiz():
    """Retorna o registro do Quiz-Service, ou None se o arquivo não existir."""
    if not REGISTRO_JEST.exists():
        return None
    d = json.loads(REGISTRO_JEST.read_text(encoding="utf-8"))
    return {
        "repositorio": d["repositorio"],
        "commit": d["commit"],
        "branch": d["branch"],
        "gerado_em": d["gerado_em"],
        "procedimento": d["procedimento"],
        "tipos": [
            {
                "tipo": nome,
                "cobertos": d["total"][chave]["covered"],
                "total": d["total"][chave]["total"],
                "percentual": d["total"][chave]["pct"],
            }
            for chave, nome in TIPOS.items()
        ],
    }


def qrapids():
    """Retorna a tabela do qrapids.csv (provisória)."""
    return pd.read_csv(QRAPIDS)

def sistema_resultados():
    """Resultado de teste de sistema (contrato em dashboard/config/resultados_sistema.json)."""
    return json.loads((RAIZ / "dashboard" / "config" / "resultados_sistema.json").read_text(encoding="utf-8"))