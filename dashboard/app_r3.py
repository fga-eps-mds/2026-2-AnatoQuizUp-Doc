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


SECOES = [
    ("pipelines", "Pipelines de CI/CD", "Execuções, taxas e workflows"),
    ("pull-requests", "Pull requests", "Revisões, merges e situação dos PRs"),
    ("releases", "Releases e implantação", "Tags, orçamento e deploy"),
    ("defeitos", "Defeitos e mudanças", "Evidências e revisão auxiliar"),
    ("qualidade", "Qualidade do produto", "SonarCloud, Jest e Q-Rapids"),
    ("evm", "EVM e custos", "Planejado, agregado e custo aproximado"),
    ("riscos", "Riscos, pessoas e cadência", "Riscos, capacidade e entregas"),
    ("decisoes", "Decisões gerenciais", "Decisões e resultados verificados"),
    ("canvas", "Canvas Analytics", "Síntese integrada da R3"),
]


def ancora(identificador: str) -> None:
    """Cria um destino estável para os atalhos da barra lateral."""
    st.markdown(f'<span id="{identificador}"></span>', unsafe_allow_html=True)


def barra_lateral() -> None:
    st.sidebar.markdown("## Navegação")
    st.sidebar.caption("Encontre rapidamente uma área do Dashboard R3.")
    busca = st.sidebar.text_input(
        "Buscar seção",
        placeholder="Ex.: qualidade, CI/CD...",
    ).strip().casefold()

    encontradas = [
        secao for secao in SECOES
        if not busca or busca in " ".join(secao[1:]).casefold()
    ]
    if not encontradas:
        st.sidebar.info("Nenhuma seção encontrada.")
    else:
        for identificador, titulo, descricao in encontradas:
            st.sidebar.markdown(
                f'<a class="nav-r3" href="#{identificador}" target="_self">'
                f'<strong>{titulo}</strong><small>{descricao}</small></a>',
                unsafe_allow_html=True,
            )

    st.sidebar.divider()
    st.sidebar.caption(
        "Dados ausentes são exibidos como **Indisponível**, nunca como zero."
    )

@st.cache_data(show_spinner=False)
def carregar_ci(assinatura: tuple[tuple[str, int, int], ...]) -> pd.DataFrame:
    return ler_ci.tabela()


st.set_page_config(
    page_title="AnatoQuizUp · Dashboard R3",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(
    """
    <style>
    :root {
        --r3-bg: #e9eef5;
        --r3-surface: #ffffff;
        --r3-border: #dfe6ef;
        --r3-text: #172033;
        --r3-muted: #5f6b7a;
        --r3-accent: #3157d5;
    }
    [data-testid="stAppViewContainer"] {
        background: var(--r3-bg);
        color: var(--r3-text);
    }
    [data-testid="stHeader"] {
        background: rgba(233, 238, 245, 0.92);
        border-bottom: 1px solid var(--r3-border);
    }
    [data-testid="stSidebar"] {
        background: var(--r3-surface);
        border-right: 1px solid var(--r3-border);
    }
    .block-container {
        max-width: 1480px;
        padding-top: 2.2rem;
        padding-bottom: 4rem;
    }
    h1, h2, h3 {
        color: var(--r3-text);
        letter-spacing: -0.02em;
    }
    h2 {
        margin-top: 1.4rem;
        padding-top: 0.5rem;
        border-top: 1px solid var(--r3-border);
    }
    [data-testid="stMetric"],
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background: var(--r3-surface);
        border: 1px solid var(--r3-border);
        border-radius: 12px;
        box-shadow: 0 4px 14px rgba(31, 45, 61, 0.05);
    }
    [data-testid="stMetric"] {
        padding: 0.9rem 1rem;
    }
    .nav-r3 {
        display: block;
        margin: 0.35rem 0;
        padding: 0.65rem 0.75rem;
        color: var(--r3-text) !important;
        text-decoration: none !important;
        background: #f7f9fc;
        border: 1px solid transparent;
        border-radius: 9px;
    }
    .nav-r3:hover {
        background: #eef2ff;
        border-color: #cdd7ff;
        color: var(--r3-accent) !important;
    }
    .nav-r3 small {
        display: block;
        margin-top: 0.12rem;
        color: var(--r3-muted);
        font-size: 0.76rem;
        line-height: 1.25;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
barra_lateral()
ancora("topo")
st.title("AnatoQuizUp · Dashboard Analítico R3")
st.caption(
    "Horário de Brasília. Cada número traz a fonte e a data da captura. "
    "Lacunas aparecem como 'indisponível' com o motivo."
)

# ---------------------------------------------------------------- CI/CD
ancora("pipelines")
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
    tabela_main = ci[colunas_main].rename(columns={
            "repositorio": "Repositório",
            "ci_main_execucoes": "CI main: execuções",
            "ci_main_quebras": "CI main: quebras 1ª tentativa",
            "ci_main_taxa_%": "CI main: taxa (%)",
            "ci_main_sem_1a_tentativa": "CI main: sem dado 1ª tentativa",
            "cd_main_execucoes": "CD main: execuções",
            "cd_main_quebras": "CD main: quebras 1ª tentativa",
            "cd_main_taxa_%": "CD main: taxa (%)",
            "cd_main_sem_1a_tentativa": "CD main: sem dado 1ª tentativa",
        })
    tabela_main["CD main: taxa (%)"] = tabela_main["CD main: taxa (%)"].map(
        lambda valor: "Indisponível" if pd.isna(valor) else f"{valor:.1f}",
    )
    st.dataframe(tabela_main, hide_index=True, width="stretch")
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
ancora("pull-requests")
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
ancora("releases")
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
        "Cada linha representa uma versão técnica. O Web aparece duas vezes porque possui "
        "as versões 0.0.7 e 0.0.5, associadas a commits diferentes. Tags que apontam para "
        "o mesmo commit não contam como releases distintas."
    )
    tecnicas = releases[releases["repo"] != "Doc"].copy()

    def situacao_deploy(linha: pd.Series) -> str:
        registro = str(linha["deploy_homologacao"]).casefold()
        observacao = str(linha.get("observacao", "")).casefold()
        if registro.startswith("sim"):
            return "Comprovado por SHA"
        if "netlify" in observacao and "sem sha" in observacao:
            return "Documentado no Netlify; SHA não comprovado"
        return "Sem evidência de deploy vinculada ao SHA"

    tecnicas["Situação do deploy"] = tecnicas.apply(situacao_deploy, axis=1)
    tabela_tecnicas = tecnicas[["repo", "tag", "commit", "Situação do deploy", "observacao"]].rename(
        columns={
            "repo": "Repositório",
            "tag": "Versão",
            "commit": "Commit",
            "observacao": "Evidência / observação",
        }
    )
    st.dataframe(
        tabela_tecnicas,
        hide_index=True, width="stretch",
    )

# ---------------------------------------------------------------- Defeitos e mudanças (E1)

ancora("defeitos")
st.header("Defeitos e mudanças (E1)")
st.info("E1 oficial: issues desabilitadas nos repositórios de código; a classificação por PR é o proxy (ver tabela de estado).")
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

ancora("qualidade")
st.header("Qualidade do produto")
st.caption(
    "Métricas SonarCloud usam a captura mais recente disponível por repositório, com data e commit. "
    "A meta de cobertura vem de metas.json. Não há pesos aprovados para compor um índice geral."
)

st.subheader("Métricas SonarCloud")
meta_cobertura_r3 = metas_json.get("releases", {}).get("R3", {}).get("meta_cobertura")
sonar = painel.sonar_metricas(meta_cobertura_r3)
if sonar.empty:
    st.caption("Indisponível: nenhuma captura SonarCloud compatível encontrada.")
else:
    metricas_resumo = [
        "coverage", "duplicated_lines_density", "complexity", "security_rating",
        "tests", "test_failures", "test_errors",
    ]
    resumo = (
        sonar[sonar["metrica"].isin(metricas_resumo)]
        .pivot_table(
            index=["repositorio", "captura_utc", "commit"],
            columns="metrica", values="valor", aggfunc="first",
        )
        .reset_index()
    )
    for coluna in metricas_resumo:
        if coluna not in resumo:
            resumo[coluna] = "Indisponível"

    def nota_seguranca(valor: object) -> str:
        try:
            nota = int(float(valor))
        except (TypeError, ValueError):
            return "Indisponível"
        return {1: "A", 2: "B", 3: "C", 4: "D", 5: "E"}.get(nota, str(valor))

    resumo["security_rating"] = resumo["security_rating"].map(nota_seguranca)
    resumo["commit"] = resumo["commit"].fillna("Indisponível").astype(str).str[:7]
    resumo = resumo.rename(columns={
        "repositorio": "Repositório",
        "captura_utc": "Captura (UTC)",
        "commit": "Commit",
        "coverage": "Cobertura (%)",
        "duplicated_lines_density": "Duplicação (%)",
        "complexity": "Complexidade",
        "security_rating": "Segurança",
        "tests": "Testes",
        "test_failures": "Falhas",
        "test_errors": "Erros",
    })
    st.dataframe(resumo, hide_index=True, width="stretch")
    st.caption(
        "Segurança segue a classificação do SonarCloud (A é a melhor nota). As demais "
        "métricas são apresentadas como diagnóstico; sem limite aprovado, não são marcadas "
        "como boas ou ruins."
    )

    cobertura = sonar[sonar["metrica"] == "coverage"].copy()
    st.subheader("Cobertura comparada à meta da R3")
    if cobertura.empty:
        st.caption("Indisponível: não há medição de cobertura para comparar com a meta.")
    else:
        cobertura = cobertura[["repositorio", "valor", "meta", "status", "contribuicao"]].rename(
            columns={
                "repositorio": "Repositório",
                "valor": "Cobertura (%)",
                "meta": "Meta da R3",
                "status": "Situação da cobertura",
                "contribuicao": "Diferença para a meta",
            }
        )
        st.dataframe(cobertura, hide_index=True, width="stretch")
    st.caption(
        "A cobertura é a única métrica com meta aprovada para a R3. Por isso, não são "
        "exibidas metas artificiais nem um índice composto para as outras medições."
    )
    with st.expander("Ver rastreabilidade técnica das capturas SonarCloud"):
        detalhes_sonar = sonar[[
            "repositorio", "metrica", "valor", "subcaracteristica", "captura_utc", "commit"
        ]].rename(columns={
            "repositorio": "Repositório",
            "metrica": "Métrica técnica",
            "valor": "Valor",
            "subcaracteristica": "Característica de qualidade",
            "captura_utc": "Captura (UTC)",
            "commit": "Commit",
        })
        st.dataframe(detalhes_sonar, hide_index=True, width="stretch")

st.caption(
    "Cobertura unitária por Jest: registro em coletas-r3/ (commit feb9996, branch main). "
    "Coberturas Jest de outros repositórios e cobertura por nível sem relatório aparecem "
    "como indisponíveis."
)
st.subheader("Cobertura Jest por repositório e nível")
st.caption(
    "Registros em coletas-r3/jest/. Nível completo = suíte inteira; unitário = tests/unit; "
    "integração = tests/integration; componentes = Web test/unit. Sistema e GUI (e2e): ver tabela de estado."
)
jest_registros = painel.registros_jest()
if jest_registros.empty:
    st.caption("Nenhum registro Jest encontrado em coletas-r3/jest/.")
else:
    st.dataframe(jest_registros, hide_index=True, width="stretch")
    st.caption("Cobertura unitária do ChatbotOSCE (37%) é parcial por desenho: rotas, proxy e configuração são cobertos pela integração (97%).")

st.subheader("Resultado de teste de sistema (não é cobertura)")
sis = painel.sistema_resultados()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Aprovados", sis["aprovados"])
c2.metric("Falhas", sis["falhas"])
c3.metric("Bloqueados", sis["bloqueados"])
c4.metric("Total de casos", sis["total"])
st.caption(f"Período: {sis['periodo']} · {sis['ambiente']}. Resultado de teste de sistema, não cobertura de código.")
st.caption("Não equivale à versão feb9996: os casos foram executados em deploy anterior, sem equivalência comprovada.")

st.subheader("Hierarquia Q-Rapids")
st.caption(
    "Mapeamento da equipe entre métricas, fatores e a ISO/IEC 25010. "
    "Não é a hierarquia oficial do Q-Rapids e aguarda validação do professor."
)
st.dataframe(painel.qrapids(), hide_index=True, width="stretch")

st.subheader("Não cobertos")
st.caption(
    "Confiabilidade e manutenibilidade como rating: a captura não traz reliability_rating nem sqale_rating. "
    "Desempenho e usabilidade: sem métrica no SonarCloud."
)

from dashboard.r3.paineis_gestao import mostrar_paineis_gestao

st.divider()
totais_gestao = mostrar_paineis_gestao()

from dashboard.r3.canvas import linha_custo_evm, linha_r3_escopo, linha_qualidade

ancora("canvas")
st.header("Canvas Analytics")
aceites_df = pd.read_csv(RAIZ / "dashboard" / "config" / "aceites.csv")
evm_por_release = {registro["Release"]: registro for registro in totais_gestao}
linhas_canvas = []
for release in ("R1", "R2"):
    registro = evm_por_release[release]
    implementadas, planejadas = registro["US implementadas / US planejadas"].split("/")
    linhas_canvas.append({
        "Release": release,
        "US planejadas": f"{planejadas} itens" if release == "R1" else planejadas,
        "US aprovadas": "-",
        "US implementadas": f"{implementadas} itens" if release == "R1" else implementadas,
        **linha_custo_evm(registro),
    })

linhas_canvas.append({
    **linha_r3_escopo(aceites_df),
    **linha_custo_evm(evm_por_release["R3"]),
    **linha_qualidade(),
})

st.dataframe(pd.DataFrame(linhas_canvas).astype("string").fillna("—"), hide_index=True, width="stretch")


st.caption(
    "Custos e prazos usam os mesmos valores do painel EVM por release. "
    "Na R1, a unidade histórica disponível é item, não US; o aceite documental de R1 e R2 permanece indisponível."
)

from dashboard.r3.estado import mostrar_estado

st.divider()
mostrar_estado()
