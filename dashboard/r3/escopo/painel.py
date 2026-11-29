"""Escopo do sequenciador e evidências de aceite."""
import json
import re
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st


ISSUE_GITHUB = re.compile(
    r"https://github\.com/fga-eps-mds/2026-([12])-AnatoQuizUp-([\w-]+)/issues/([1-9][0-9]*)",
    re.ASCII,
)
CONFIG = Path(__file__).resolve().parents[2] / "config"
NUMERO_ISSUE = re.compile(r"/issues/([1-9][0-9]*)$")


def links_issues(valor):
    links = []
    for url in str(valor).split(";"):
        url = url.strip()
        match = ISSUE_GITHUB.fullmatch(url)
        if match:
            semestre, repositorio, numero = match.groups()
            links.append(f"[{repositorio} 2026.{semestre} #{numero}]({url})")
    return " · ".join(links) or "—"


def texto_celula(valor):
    return escape(str(valor)).replace("|", "&#124;").replace("$", "&#36;").replace("\n", " ")


def numero_issue(url):
    correspondencia = NUMERO_ISSUE.search(str(url))
    return correspondencia.group(1) if correspondencia else None

def contar_us_r3(aceites):
    """Devolve (planejadas, aprovadas, implementadas) da R3, sem exibir nada."""
    escopo = json.loads((CONFIG / "evm-escopo.json").read_text(encoding="utf-8-sig"))["R3"]
    planejadas = list(escopo["itens"])
    aceites_r3 = aceites.loc[aceites["release"] == "R3"].copy()
    aceites_r3["numero_issue"] = aceites_r3["issue"].map(numero_issue)
    por_issue = aceites_r3.set_index("numero_issue")
    aprovadas = sum(numero in por_issue.index for numero in planejadas)
    implementadas = int(escopo.get("implementadas", 0))
    return len(planejadas), aprovadas, implementadas

def mostrar_execucao_r3(aceites):
    escopo = json.loads((CONFIG / "evm-escopo.json").read_text(encoding="utf-8-sig"))["R3"]
    planejadas = list(escopo["itens"])
    aceites_r3 = aceites.loc[aceites["release"] == "R3"].copy()
    aceites_r3["numero_issue"] = aceites_r3["issue"].map(numero_issue)
    por_issue = aceites_r3.set_index("numero_issue")
    aprovadas = sum(numero in por_issue.index for numero in planejadas)
    implementadas = int(escopo.get("implementadas", 0))

    st.subheader("Planejamento, implementação e aceite final da R3")
    colunas = st.columns(4)
    colunas[0].metric("US planejadas", len(planejadas))
    colunas[1].metric(
        "Aprovadas para desenvolvimento",
        f"{aprovadas}/{len(planejadas)}",
        f"{aprovadas / len(planejadas):.0%}",
    )
    colunas[2].metric(
        "US implementadas",
        f"{implementadas}/{len(planejadas)}",
        f"{implementadas / len(planejadas):.0%}",
    )
    colunas[3].metric("Aceite final", "Em aberto")
    st.caption(
        "Aprovação para desenvolvimento, implementação e aceite final são eventos diferentes. "
        "As US implementadas permanecem com aceite final em aberto até a validação dos POs."
    )
    linhas = []
    for numero in planejadas:
        registro = por_issue.loc[numero] if numero in por_issue.index else None
        linhas.append({
            "US": registro["historia"] if registro is not None else f"Issue #{numero}",
            "Issue": registro["issue"] if registro is not None else f"https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/{numero}",
            "Aprovação para desenvolvimento": "Aprovada" if registro is not None else "Sem registro",
            "Implementação": "Implementada" if implementadas == len(planejadas) else "Verificação necessária",
            "Aceite final": "Em aberto",
            "PO": registro["po"] if registro is not None else "-",
            "Data da aprovação": registro["data_aceite"] if registro is not None and pd.notna(registro["data_aceite"]) else "Data indisponível",
        })
    st.dataframe(
        pd.DataFrame(linhas),
        hide_index=True,
        width="stretch",
        column_config={
            "Issue": st.column_config.LinkColumn("Issue", display_text=r"/issues/([0-9]+)$"),
        },
    )


def mostrar_sequenciador(sequenciador):
    linhas = [
        "| Etapa | Cartão | Esforço | Valor | Issues vinculadas |",
        "| --- | --- | --- | --- | --- |",
    ]
    colunas = ["etapa", "item", "esforco", "valor", "issue_vinculada"]
    for etapa, item, esforco, valor, issues in sequenciador[colunas].fillna("").itertuples(index=False, name=None):
        dados = [texto_celula(campo) for campo in (etapa, item, esforco, valor)]
        linhas.append("| " + " | ".join([*dados, links_issues(issues)]) + " |")
    st.markdown("\n".join(linhas))


def mostrar(sequenciador, aceites, hipoteses):
    st.header("Escopo aprovado na Lean Inception")
    total = sequenciador["item"].dropna().nunique()
    st.caption(f"{total} cartões aprovados pelos POs no Teams, conforme registro da equipe.")
    mostrar_sequenciador(sequenciador)
    st.caption("O marco MVP aparece após a etapa 4 no Sequenciador da Lean Inception.")
    st.caption("E = esforço · $ = valor de negócio · ♥ = experiência do usuário (UX). A repetição indica o nível.")
    st.caption("US = história de usuário · PO = Product Owner (responsável pelo produto) · MVP = produto mínimo viável.")

    st.info("US11 — Ajuda por IA retirada do escopo atual. Permanece o campo Saiba mais, já existente no banco.")
    mostrar_execucao_r3(aceites)
    with st.expander(f"Evidências de aprovação das US ({len(aceites)})"):
        st.caption("XP = pontos de experiência · OSCE = exame clínico objetivo estruturado.")
        st.caption(
            "Data em branco indica que a data exata do aceite não consta nas referências consultadas. "
            "O link de evidência abre o canal do Discord."
        )
        st.dataframe(
            aceites.fillna(""),
            hide_index=True,
            column_config={
                "historia": "História",
                "issue": st.column_config.LinkColumn("Issue no GitHub", display_text=r"/issues/([0-9]+)$"),
                "release": "Release",
                "data_aceite": "Data do aceite",
                "po": "PO",
                "evidencia_link": st.column_config.LinkColumn("Evidência", display_text="Discord"),
            },
            column_order=["historia", "issue", "po", "data_aceite", "release", "evidencia_link"],
        )

    st.subheader("Hipóteses do Canvas MVP")
    st.caption(
        "Os limiares são propostas definidas em 27/11/2026 antes da coleta deste painel. "
        "Amostras controladas verificam as fórmulas, mas não substituem dados de uso real. "
        "Só é possível validar uma hipótese de negócio depois de confirmar o critério e registrar "
        "a versão, o período, a amostra e a fonte dos resultados reais."
    )
    tabela = hipoteses.copy()
    resultado = tabela["resultado"].fillna("")
    tem_evidencia = tabela[["limiar", "fonte", "versao_avaliada", "periodo", "amostra", "data_definicao"]].astype("string").fillna("").apply(
        lambda coluna: coluna.str.strip().ne("")
    ).all(axis=1)
    tabela["status"] = "Indisponível"
    limiar_confirmado = ~tabela["limiar"].fillna("").str.startswith("Proposto:")
    for status in ("Amostra controlada", "Parcial"):
        tabela.loc[tem_evidencia & resultado.str.startswith(f"{status} - "), "status"] = status
    for status in ("Validada", "Não validada", "Limiar posterior à coleta"):
        elegivel = tem_evidencia if status == "Limiar posterior à coleta" else tem_evidencia & limiar_confirmado
        tabela.loc[elegivel & resultado.str.startswith(f"{status} — "), "status"] = status
    tabela["resultado"] = resultado.str.replace(
        r"^(Indisponível|Amostra controlada|Parcial|Validada|Não validada|Limiar posterior à coleta) - ", "", regex=True
    ).replace("", "—")
    st.dataframe(tabela.fillna("—"), hide_index=True, column_config={"resultado": "Resultado ou justificativa"})
