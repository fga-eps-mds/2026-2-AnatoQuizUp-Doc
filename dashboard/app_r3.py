"""Dashboard Analítico R3 — AnatoQuizUp.

Lê apenas os contratos da pasta dashboard/config/ e as capturas em
analytics-raw-data/. Não altera o app do R2 (dashboard/app.py).
"""

import sys
from pathlib import Path
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]  # pasta do Doc
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import pandas as pd
import streamlit as st

from dashboard.r3.ci import ler_ci, ler_prs
from dashboard.r3.qualidade import defeitos


st.set_page_config(page_title="AnatoQuizUp · Dashboard R3", layout="wide")
st.title("AnatoQuizUp · Dashboard Analítico R3")
st.caption(
    "Horário de Brasília. Cada número traz a fonte e a data da captura. "
    "Lacunas aparecem como 'indisponível' com o motivo."
)

# ---------------------------------------------------------------- CI/CD
st.header("Pipelines de CI/CD")
st.caption(
    "Captura de 27/11/2026, primeira tentativa. CI na main = push em main; "
    "CD na main = workflow_run em main (implantação após CI concluído); "
    "PR = validação antes do merge. Taxa = sucessos ÷ (sucessos + quebras)."
)

ci = ler_ci.tabela()
if ci.empty:
    st.info("Indisponível: nenhuma captura de runs encontrada.")
else:
    colunas_ci = [
        "repositorio", "coleta", "execucoes", "sucessos", "quebras", "cancelados",
        "reexecucoes", "taxa_sucesso_%",
    ]
    st.subheader("Total de execuções (Opção A)")
    st.dataframe(ci[colunas_ci], hide_index=True, width="stretch")

    st.subheader("Integração contínua na main (Opção B) e implantação")
    colunas_main = [
        "repositorio", "ci_main_execucoes", "ci_main_quebras", "ci_main_taxa_%",
        "cd_main_execucoes", "cd_main_quebras", "cd_main_taxa_%",
    ]
    st.dataframe(ci[colunas_main], hide_index=True, width="stretch")
    st.caption(
        "CD na main é tentativa de implantação, não commit implantado. "
        "O commit implantado é verificado na seção de releases."
    )

    manuais = ci[ci["cd_manual_execucoes"].fillna(0) > 0]
    if not manuais.empty:
        st.subheader("CD manual (workflow_dispatch)")
        st.dataframe(
            manuais[["repositorio", "cd_manual_execucoes", "cd_manual_taxa_%"]],
            hide_index=True, width="stretch",
        )

    st.subheader("Validação em Pull Request")
    colunas_pr = ["repositorio", "pr_execucoes", "pr_quebras", "pr_taxa_%"]
    st.dataframe(ci[colunas_pr], hide_index=True, width="stretch")
    st.caption(
        "PR tem taxa menor que a da main porque o código ainda está em revisão. "
        "Não é leitura de qualidade isolada."
    )

# ---------------------------------------------------------------- PRs
st.header("Pull requests")
st.caption(
    "Captura por repositório, com data. Taxa de merge = mergeados ÷ (mergeados + fechados sem merge). "
    "Abertos ficam fora da taxa."
)
prs = ler_prs.tabela()
if prs.empty:
    st.info("Indisponível: nenhuma captura de PRs encontrada.")
else:
    colunas_prs = {
        "repositorio": "Repositório",
        "coleta": "Coleta",
        "total": "Total",
        "abertos": "Abertos",
        "mergeados": "Mergeados",
        "fechados_sem_merge": "Fechados sem merge",
        "com_revisao": "Com revisão",
        "taxa_merge_%": "Taxa de merge (%)",
    }
    tabela_prs = prs[list(colunas_prs)].rename(columns=colunas_prs)
    st.dataframe(tabela_prs, hide_index=True, width="stretch")

# ---------------------------------------------------------------- Releases
st.header("Releases e implantação")
st.caption(
    "Fonte: dashboard/config/releases.csv (tags verificadas com git tag e GitHub) e "
    "dashboard/config/metas.json (orçamento). A situação do deploy distingue comprovação "
    "por SHA e documentação em ambiente de homologação sem SHA registrado."
)

try:
    releases = pd.read_csv("dashboard/config/releases.csv")
except FileNotFoundError:
    releases = None

try:
    metas_json = json.loads(Path("dashboard/config/metas.json").read_text(encoding="utf-8"))
    orcamentos = {k: v.get("orcamento") for k, v in metas_json.get("releases", {}).items()}
except (FileNotFoundError, json.JSONDecodeError):
    orcamentos = {}

if releases is None or releases.empty:
    st.info("Indisponível: dashboard/config/releases.csv não encontrado ou vazio.")
else:
    # Releases do produto (tags do Doc)
    st.subheader("Releases do produto (Doc)")
    produto = releases[releases["repo"] == "Doc"].copy()
    produto["orcamento"] = produto["tag"].map(orcamentos)
    st.dataframe(
        produto[["tag", "tipo", "data", "commit", "escopo", "deploy_homologacao", "orcamento"]],
        hide_index=True, width="stretch",
    )

    deploy = releases["deploy_homologacao"].astype("string")
    shas = deploy.str.extract(r"(?i)\bsim\b.*?\bsha\s+([0-9a-f]{7,40})\b")[0]
    commits = releases["commit"].astype("string").str.lower().str.strip()
    prefix_confere = pd.Series(
        [
            bool(sha and commit and (sha.lower().startswith(commit) or commit.startswith(sha.lower())))
            for sha, commit in zip(shas.fillna(""), commits.fillna(""))
        ],
        index=releases.index,
    )
    sha_verificavel = (
        shas.notna()
        & commits.notna()
        & prefix_confere
    )
    documentadas = deploy.str.contains(r"\bdocumentado\b", case=False, na=False)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Realizadas (R1/R2)", int(produto["tag"].isin(["R1", "R2"]).sum()))
    c2.metric("Planejadas (R3)", int(produto["tag"].eq("R3").sum()))
    c3.metric("Comprovadas por SHA", int(sha_verificavel.sum()))
    c4.metric("Documentadas (sem SHA)", int(documentadas.sum()))

    # Versões técnicas dos serviços
    st.subheader("Versões técnicas dos serviços")
    st.caption(
        "Tags 0.0.x apontam para commits que se repetem entre tags (criadas em lote). "
        "Não contam como releases distintas."
    )
    tecnicas = releases[releases["repo"] != "Doc"]
    observacoes = [
        f"{linha.repo} {linha.tag}: {linha.observacao}"
        for linha in tecnicas[["repo", "tag", "observacao"]].dropna(subset=["observacao"]).itertuples()
    ]
    if observacoes:
        st.caption("Observações: " + " · ".join(observacoes))
    st.dataframe(
        tecnicas[["repo", "tag", "commit", "deploy_homologacao"]],
        hide_index=True, width="stretch",
    )

# ---------------------------------------------------------------- Defeitos e mudanças (E1)

st.header("Defeitos e mudanças (proxy por PR)")
st.caption(
    "Classificação revisada de PRs de correção (dashboard/config/defeitos_revisados.csv). "
    "Defeito de produto = correção de comportamento percebido pelo usuário, em src/ de runtime, "
    "sem mocks nem testes. Não é contagem de issues: não existem issues de defeito nos "
    "repositórios de código; o backlog de defeitos está no ZenHub e no Doc."
)

resumo_defeitos = defeitos.resumo()
if resumo_defeitos.empty:
    st.info("Indisponível: dashboard/config/defeitos_revisados.csv não encontrado ou vazio.")
else:
    st.dataframe(resumo_defeitos, hide_index=True, width="stretch")
    c1, c2, c3 = st.columns(3)
    c1.metric("Defeitos de produto", int(resumo_defeitos["defeito_produto"].sum()))
    c2.metric("Melhorias de produto", int(resumo_defeitos["melhoria_produto"].sum()))
    c3.metric("DevOps / dependências", int(resumo_defeitos["devops"].sum()))

    st.subheader("PRs classificados como defeito de produto")
    st.dataframe(
        defeitos.prs_de_defeito()[["repositorio", "pr", "data_merge", "titulo", "motivo"]],
        hide_index=True, width="stretch",
    )
    st.caption(
        "Ressalvas: PR 29 (Web) depende de confirmar se o mockAuthService rodava em produção; "
        "PR 53 (Web) depende de a mudança do fundo do avatar ser correção, não funcionalidade nova."
    )

# ---------------------------------------------------------------- Qualidade (E4)
from dashboard.r3.qualidade import painel

st.header("Qualidade do produto")
st.caption(
    "Cobertura unitária do Quiz-Service: registro em coletas-r3/ (commit feb9996, branch main). "
    "Demais repositórios e níveis sem captura na janela da R3 aparecem como indisponível."
)

st.subheader("Cobertura unitária (Jest)")
quiz = painel.cobertura_quiz()
if quiz is None:
    st.info("Indisponível: registro de cobertura do Quiz-Service não encontrado em coletas-r3/.")
else:
    st.caption(
        f"{quiz['repositorio']} · commit {quiz['commit']} · branch {quiz['branch']} · "
        f"executado em 28/11/2026, 14h17 · {quiz['procedimento'].replace('suites', 'suítes')}"
    )
    st.dataframe(pd.DataFrame(quiz["tipos"]), hide_index=True, width="stretch")

for repo in ["BFF", "Usuario-Service", "Web"]:
    st.info(f"Indisponível para {repo}: sem captura de cobertura na janela da R3.")

st.subheader("Cobertura por nível de teste")
st.info(
    "Indisponível: integração, GUI e sistema como cobertura. O repositório não tem relatório de cobertura por nível. "
    "O resultado de teste de sistema aparece abaixo, separado."
)

st.subheader("Resultado de teste de sistema (não é cobertura)")
sis = painel.sistema_resultados()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Aprovados", sis["aprovados"])
c2.metric("Falhas", sis["falhas"])
c3.metric("Bloqueados", sis["bloqueados"])
c4.metric("Total de casos", sis["total"])
st.caption(f"Período: {sis['periodo']} · {sis['ambiente']}. Resultado de teste de sistema, não cobertura de código.")
st.caption("Não equivale à versão feb9996: os casos foram executados em deploy anterior, sem equivalência comprovada.")

st.subheader("Hierarquia Q-Rapids (provisória)")
st.caption(
    "Mapeamento do time, baseado na ISO/IEC 25010. Não é a hierarquia oficial do Q-Rapids. "
    "Aguarda validação do professor."
)
st.dataframe(painel.qrapids(), hide_index=True, width="stretch")

st.subheader("Não cobertos")
st.info(
    "Confiabilidade e manutenibilidade como rating: a captura não traz reliability_rating nem sqale_rating. "
    "Desempenho e usabilidade: sem métrica no SonarCloud."
)