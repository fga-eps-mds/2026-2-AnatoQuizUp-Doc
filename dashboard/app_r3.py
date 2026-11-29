"""Dashboard Analítico R3 — AnatoQuizUp.

Lê contratos, capturas de analytics-raw-data/ e registros de coletas-r3/.
Não altera o app do R2 (dashboard/app.py).
"""

import sys
from pathlib import Path
import json

RAIZ = Path(__file__).resolve().parents[1]  # pasta do Doc
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import pandas as pd
import streamlit as st

from dashboard.r3.ci import ler_ci, ler_prs
from dashboard.r3.qualidade import defeitos

from dashboard.r3.lacunas import LACUNAS

st.header("Estado dos indicadores")
st.dataframe(
    pd.DataFrame(LACUNAS, columns=["Indicador", "Motivo", "Estado"]),
    hide_index=True, width="stretch",
)

@st.cache_data(show_spinner=False)
def carregar_ci(assinatura: tuple[tuple[str, int, int], ...]) -> pd.DataFrame:
    return ler_ci.tabela()


st.set_page_config(page_title="AnatoQuizUp · Dashboard R3", layout="wide")
st.title("AnatoQuizUp · Dashboard Analítico R3")
st.caption(
    "Horário de Brasília. Cada número traz a fonte e a data da captura. "
    "Lacunas aparecem como 'indisponível' com o motivo."
)

# ---------------------------------------------------------------- CI/CD
st.header("Pipelines de CI/CD")
st.caption(
    "Captura de 27/11/2026. Cada id de run conta uma vez; reexecuções não somam "
    "execuções e aparecem em coluna própria. As quebras e taxas usam a primeira tentativa "
    "disponível; o export não traz a tentativa inicial de runs reexecutados. "
    "CI na main = push em main; "
    "CD na main = workflow_run em main (implantação após CI concluído); "
    "PR = validação antes do merge. Taxa = sucessos ÷ (sucessos + quebras)."
)

ci = carregar_ci(ler_ci.assinatura_fontes())
if ci.empty:
    st.info("Indisponível: nenhuma captura de runs encontrada.")
else:
    colunas_ci = [
        "repositorio", "coleta", "execucoes", "sucessos", "quebras", "cancelados",
        "reexecucoes", "sem_dado_1a_tentativa", "taxa_sucesso_%",
    ]
    st.subheader("Total de execuções (Opção A)")
    st.dataframe(
        ci[colunas_ci].rename(columns={
            "repositorio": "Repositório",
            "coleta": "Coleta",
            "execucoes": "Execuções (IDs únicos)",
            "sucessos": "Sucessos na 1ª tentativa",
            "quebras": "Quebras na 1ª tentativa",
            "cancelados": "Cancelados na 1ª tentativa",
            "reexecucoes": "Runs reexecutados",
            "sem_dado_1a_tentativa": "Sem dado da 1ª tentativa",
            "taxa_sucesso_%": "Taxa de sucesso (%)",
        }),
        hide_index=True, width="stretch",
    )

    st.subheader("Integração contínua na main (Opção B) e implantação")
    colunas_main = [
        "repositorio", "ci_main_execucoes", "ci_main_quebras", "ci_main_taxa_%",
        "ci_main_sem_1a_tentativa", "cd_main_execucoes", "cd_main_quebras",
        "cd_main_taxa_%", "cd_main_sem_1a_tentativa",
    ]
    st.dataframe(
        ci[colunas_main].rename(columns={
            "repositorio": "Repositório",
            "ci_main_execucoes": "CI main: execuções",
            "ci_main_quebras": "CI main: quebras 1ª tentativa",
            "ci_main_taxa_%": "CI main: taxa (%)",
            "ci_main_sem_1a_tentativa": "CI main: sem dado 1ª tentativa",
            "cd_main_execucoes": "CD main: execuções",
            "cd_main_quebras": "CD main: quebras 1ª tentativa",
            "cd_main_taxa_%": "CD main: taxa (%)",
            "cd_main_sem_1a_tentativa": "CD main: sem dado 1ª tentativa",
        }),
        hide_index=True, width="stretch",
    )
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

    st.subheader("Distribuição por workflow")
    workflows = pd.DataFrame([
        {"repositorio": linha.repositorio, **workflow}
        for linha in ci.itertuples()
        for workflow in linha.detalhe_workflows
    ])
    if workflows.empty:
        st.info("Indisponível: as capturas não contêm workflows.")
    else:
        st.dataframe(
            workflows[[
                "repositorio", "workflow", "execucoes", "reexecucoes",
                "sucessos", "quebras", "sem_dado_1a_tentativa",
            ]].rename(columns={
                "repositorio": "Repositório",
                "workflow": "Workflow",
                "execucoes": "Execuções (IDs únicos)",
                "reexecucoes": "Runs reexecutados",
                "sucessos": "Sucessos na 1ª tentativa",
                "quebras": "Quebras na 1ª tentativa",
                "sem_dado_1a_tentativa": "Sem dado da 1ª tentativa",
            }),
            hide_index=True, width="stretch",
        )

    st.subheader("Validação em Pull Request")
    colunas_pr = [
        "repositorio", "pr_execucoes", "pr_quebras", "pr_taxa_%",
        "pr_sem_1a_tentativa",
    ]
    st.dataframe(
        ci[colunas_pr].rename(columns={
            "repositorio": "Repositório",
            "pr_execucoes": "Execuções de PR (IDs únicos)",
            "pr_quebras": "Quebras na 1ª tentativa",
            "pr_taxa_%": "Taxa de sucesso (%)",
            "pr_sem_1a_tentativa": "Sem dado da 1ª tentativa",
        }),
        hide_index=True, width="stretch",
    )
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
    releases = pd.read_csv(RAIZ / "dashboard" / "config" / "releases.csv")
except FileNotFoundError:
    releases = None

try:
    metas_json = {}
    metas_json = json.loads((RAIZ / "dashboard" / "config" / "metas.json").read_text(encoding="utf-8"))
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

    st.subheader("Contagem de releases")
    contagem = st.columns(4)
    major_realizadas = produto["tag"].isin(["R1", "R2"]) & produto["tipo"].str.startswith("major", na=False)
    major_planejadas = produto["tag"].eq("R3") & produto["tipo"].str.startswith("major", na=False)
    minor_tags = releases["tipo"].astype("string").str.fullmatch("minor", case=False, na=False)
    contagem[0].metric("Major realizadas", int(major_realizadas.sum()))
    contagem[1].metric("Major planejadas", int(major_planejadas.sum()))
    contagem[2].metric("Tags minor técnicas", int(minor_tags.sum()))
    contagem[3].metric("Deploys registrados", int((sha_verificavel | documentadas).sum()))
    st.caption(
        "Deploy registrado com SHA ou documentação. Tags minor que apontam para o mesmo commit "
        "não representam releases distintas."
    )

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

st.header("Defeitos e mudanças (E1)")
issues_faltantes = defeitos.capturas_issues_faltantes()
if issues_faltantes:
    st.info(
        "Indisponível: faltam capturas GitHub_API-Issues dos repositórios "
        f"{', '.join(issues_faltantes)}. Capturas cujo nome identifica o repositório Doc "
        "não são usadas como fonte dos quatro repositórios de código. A consulta paginada "
        "de 28/11 não encontrou issues reais (excluídos PRs); isso não prova ausência de defeitos."
    )
else:
    st.info(
        "Indisponível: as capturas existentes ainda não fornecem, em conjunto, "
        "release atribuída e evidência de PR vinculado/mergeado para calcular identificados × corrigidos."
    )
st.caption(
    "A métrica exigida é issue identificada × corrigida e mudança identificada × implementada, "
    "por release. A classificação manual de PRs abaixo é somente uma análise auxiliar e não "
    "substitui essa fonte."
)

st.caption("Reteste: pendente. Nenhum reteste de defeito está registrado em docs/qualidade/resultados-testes.md para as issues de PR.")

resumo_defeitos = defeitos.resumo()
st.subheader("Revisão auxiliar de PRs (proxy; não é a métrica E1)")
if resumo_defeitos.empty:
    st.info("Indisponível: dashboard/config/defeitos_revisados.csv não encontrado ou vazio.")
else:
    st.dataframe(resumo_defeitos, hide_index=True, width="stretch")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Defeitos de produto", int(resumo_defeitos["defeito_produto"].sum()))
    c2.metric("Melhorias de produto", int(resumo_defeitos["melhoria_produto"].sum()))
    c3.metric("DevOps / dependências", int(resumo_defeitos["devops"].sum()))
    c4.metric("Pendentes de confirmação", int(resumo_defeitos["pendente_confirmacao"].sum()))

    st.subheader("PRs classificados como defeito de produto")
    st.dataframe(
        defeitos.prs_de_defeito()[["repositorio", "pr", "data_merge", "titulo", "motivo"]],
        hide_index=True, width="stretch",
    )
    pendentes = defeitos.prs_pendentes()
    if not pendentes.empty:
        st.subheader("PRs sem classificação confirmada")
        st.dataframe(
            pendentes[["repositorio", "pr", "data_merge", "titulo", "motivo"]],
            hide_index=True, width="stretch",
        )
    st.caption(
        "PRs 29 e 53 do Web ficam fora da contagem confirmada até resolver as respectivas "
        "dúvidas de classificação."
    )

# ---------------------------------------------------------------- Qualidade (E4)
from dashboard.r3.qualidade import painel

st.header("Qualidade do produto")
st.caption(
    "Métricas SonarCloud usam a captura mais recente disponível por repositório, com data e commit. "
    "A meta de cobertura vem de metas.json. Não há pesos aprovados para compor um índice geral."
)

st.subheader("Métricas SonarCloud")
meta_cobertura_r3 = metas_json.get("releases", {}).get("R3", {}).get("meta_cobertura")
sonar = painel.sonar_metricas(meta_cobertura_r3)
if sonar.empty:
    st.info("Indisponível: nenhuma captura SonarCloud compatível encontrada.")
else:
    st.dataframe(sonar, hide_index=True, width="stretch")
    contribuicoes = sonar[sonar["status"].isin(["Meta atingida", "Abaixo da meta"])]
    st.subheader("Fatores comparáveis com meta definida")
    if contribuicoes.empty:
        st.info("Indisponível: nenhuma métrica possui simultaneamente valor e meta definida.")
    else:
        st.dataframe(
            contribuicoes[["repositorio", "metrica", "valor", "meta", "contribuicao"]],
            hide_index=True, width="stretch",
        )
    st.caption(
        "Somente a cobertura tem meta registrada (R3). Para as outras métricas, "
        "meta e contribuição ficam indisponíveis até haver limiares/pesos aprovados; "
        "não se calcula um índice composto sem essa regra."
    )

st.caption(
    "Cobertura unitária por Jest: registro em coletas-r3/ (commit feb9996, branch main). "
    "Coberturas Jest de outros repositórios e cobertura por nível sem relatório aparecem "
    "como indisponíveis."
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

for repo in ["BFF", "ChatbotOSCE", "Usuario-Service"]:
    st.info(f"Indisponível para {repo}: sem relatório de cobertura Jest na janela da R3.")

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

from dashboard.r3.paineis_brenno import mostrar_paineis_brenno

st.divider()
mostrar_paineis_brenno()

from dashboard.r3.canvas import linha_r3_escopo, linha_r3_custo, linha_qualidade

st.header("Canvas Analytics")
aceites_df = pd.read_csv(RAIZ / "dashboard" / "config" / "aceites.csv")
canvas_r3 = {**linha_r3_escopo(aceites_df), **linha_r3_custo(), **linha_qualidade()}

from dashboard.r3.canvas import linha_release_sem_dado
linhas_canvas = [
    linha_release_sem_dado("R1"),
    linha_release_sem_dado("R2"),
    {**linha_r3_escopo(aceites_df), **linha_r3_custo(), **linha_qualidade(), "Release": "R3"},
]

st.dataframe(pd.DataFrame(linhas_canvas).astype("string").fillna("indisponível"), hide_index=True, width="stretch")


st.caption("R1 e R2 sem dado de escopo e custo no mesmo formato; ver as seções de origem. R3 lida das funções de origem, sem recálculo.")