"""Estado de todos os indicadores do Dashboard R3, com medida e evidência."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from dashboard.r3.qualidade import painel

RAIZ = Path(__file__).resolve().parents[2]
EVIDENCIAS = RAIZ / "dashboard" / "config" / "estado-evidencias.json"

ESPERADO = {
    "BFF": ["completo", "unitario", "integracao"],
    "Quiz-Service": ["completo", "unitario", "integracao"],
    "Usuario-Service": ["completo", "unitario", "integracao"],
    "ChatbotOSCE": ["completo", "unitario", "integracao"],
    "Web": ["completo", "componentes"],
}
NOME_NIVEL = {
    "completo": "completo",
    "unitario": "unitário",
    "integracao": "integração",
    "componentes": "componentes (interface)",
}


def _normalizar_lacuna(estado, medida):
    """Exibe toda lacuna como indisponível, preservando a situação no motivo."""
    if estado in {"Medido", "Não aplicável"}:
        return estado, medida
    return "Indisponível", f"{estado}: {medida}"


def tabela_estado():
    ev = json.loads(EVIDENCIAS.read_text(encoding="utf-8"))
    registros = painel.registros_jest()
    linhas = []
    for repo, niveis in ESPERADO.items():
        for nivel in niveis:
            nome = f"Jest {NOME_NIVEL[nivel]} — {repo}"
            achado = pd.DataFrame()
            if not registros.empty:
                achado = registros[(registros["Repositório"] == repo) & (registros["Nível"] == nivel)]
            if not achado.empty:
                x = achado.iloc[0]
                linhas.append({
                    "Indicador": nome,
                    "Estado": "Medido",
                    "Medida": f"Linhas {x['Linhas (%)']}% · ramificações {x['Ramificações (%)']}%",
                    "Evidência": f"commit {x['Commit']} · {str(x['Gerado em'])[:16].replace('T', ' ')}",
                })
            else:
                estado, motivo = ev["jest_lacunas"].get(repo, {}).get(nivel, ["Não medido", "Sem registro de execução"])
                estado, motivo = _normalizar_lacuna(estado, motivo)
                linhas.append({
                    "Indicador": nome,
                    "Estado": estado,
                    "Medida": motivo,
                    "Evidência": "coletas-r3/jest/",
                })
    for item in ev["outros"]:
        estado, medida = _normalizar_lacuna(item["estado"], item["medida"])
        linhas.append({
            "Indicador": item["indicador"],
            "Estado": estado,
            "Medida": medida,
            "Evidência": item["evidencia"],
        })
    return pd.DataFrame(linhas, columns=["Indicador", "Estado", "Medida", "Evidência"])


def mostrar_estado():
    st.header("Estado dos indicadores")
    st.caption("Todos os indicadores do Dashboard R3. Medido = há registro com commit e data; os demais dizem o motivo.")
    tabela = tabela_estado()
    st.dataframe(tabela, hide_index=True, width="stretch")
    resumo = tabela["Estado"].value_counts()
    colunas = st.columns(len(resumo))
    for coluna, (estado, n) in zip(colunas, resumo.items()):
        coluna.metric(estado, int(n))
