import streamlit as st
import sys
import os
import pandas as pd

# Adiciona o diretório raiz ao path para importar os módulos
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from r3.ci import ler_prs, ler_ci
from r3.paineis_brenno import ler_csv, mostrar_decisoes, mostrar_evm, mostrar_riscos_pessoas
from r3.escopo.painel import mostrar

st.set_page_config(page_title="AnatoQuizUp · Dashboard R3", layout="wide")
st.html("""
<style>
[data-testid="stMainBlockContainer"] { max-width: 78rem; padding-top: 3rem; }
.r3-cabecalho { border-inline-start: .3rem solid #28a994; padding-inline-start: 1rem; margin-bottom: .75rem; }
.r3-cabecalho h1 { margin: 0; padding: 0; font-size: clamp(1.8rem, 4vw, 2.65rem); }
.r3-cabecalho p { margin: .35rem 0 0; font-size: .95rem; }
[data-testid="stMarkdownContainer"] table { width: 100%; }
[data-testid="stMarkdownContainer"] thead th { text-align: left; }
</style>
<div class="r3-cabecalho"><h1>AnatoQuizUp</h1><p>Dashboard analítico da Release 3</p></div>
""")

def mostrar_prs():
    st.header("Pull requests")
    st.caption("PR = pull request, uma proposta de alteração para revisão e integração no GitHub.")
    prs = ler_prs.tabela()
    if prs.empty:
        st.info("Nenhuma captura de PRs encontrada.")
    else:
        st.dataframe(prs, hide_index=True, width="stretch")

def mostrar_ci():
    st.header("Pipelines do GitHub Actions")
    st.caption("CI = integração contínua. CD = entrega contínua, que pode incluir a publicação em homologação.")
    ci = ler_ci.tabela()
    if ci.empty:
        st.info("Nenhuma captura de CI/CD encontrada.")
    else:
        ci = ci.rename(columns={
            "repositorio": "Repositório",
            "coleta": "Coleta",
            "total_execucoes": "Execuções",
            "sucessos": "Sucessos",
            "falhas": "Falhas",
            "cancelados": "Canceladas",
            "ignorados": "Ignoradas",
            "taxa_sucesso_%": "Taxa de sucesso (%)",
        })
        st.dataframe(ci, hide_index=True, width="stretch")
        st.caption(
            "Taxa de sucesso = sucessos ÷ (sucessos + falhas). Execuções canceladas ou "
            "ignoradas são exibidas separadamente e não entram no denominador. Cada execução "
            "de workflow do GitHub Actions é contabilizada uma vez."
        )

def mostrar_releases():
    st.header("Repositórios e releases da R3")
    pasta_config = os.path.join(os.path.dirname(__file__), "config")

    st.subheader("Repositório criado na R3")
    caminho_repositorios = os.path.join(pasta_config, "repositorios-r3.csv")
    try:
        repositorios = pd.read_csv(caminho_repositorios)
        inventario = repositorios.rename(columns={
            "repositorio": "Repositório",
            "finalidade": "Finalidade",
            "criado_em": "Criado em",
            "commits_main": "Commits na main",
            "ultimo_commit": "Último commit",
            "prs": "PRs",
            "prs_mergeados": "PRs mergeados",
            "prs_revisados": "PRs revisados",
            "execucoes_actions": "Actions",
            "sucessos_actions": "Sucessos",
            "falhas_actions": "Falhas",
            "releases_publicadas": "Releases publicadas",
            "repo_url": "Repositório no GitHub",
            "actions_url": "GitHub Actions",
            "metricas_url": "Artefato de métricas",
        })
        colunas = [
            "Repositório", "Finalidade", "Criado em", "Commits na main",
            "Último commit", "PRs", "PRs mergeados", "PRs revisados",
            "Actions", "Sucessos", "Falhas", "Releases publicadas",
            "Repositório no GitHub", "GitHub Actions", "Artefato de métricas",
        ]
        st.dataframe(
            inventario[colunas],
            hide_index=True,
            width="stretch",
            column_config={
                "Repositório no GitHub": st.column_config.LinkColumn(display_text="Abrir repositório"),
                "GitHub Actions": st.column_config.LinkColumn(display_text="Abrir execuções"),
                "Artefato de métricas": st.column_config.LinkColumn(display_text="Abrir execução"),
            },
        )
        st.caption(
            "O ChatbotOSCE possui pipeline de CI e exportação de métricas, mas não possui "
            "GitHub Release ou tag publicada na coleta. A versão do package.json não foi "
            "contabilizada como release. O artefato existe no Actions; seus valores internos "
            "não foram importados porque o conteúdo do arquivo não estava disponível na coleta."
        )
    except FileNotFoundError:
        st.warning("Arquivo repositorios-r3.csv não encontrado na pasta config.")

    st.subheader("Inventário de releases")
    caminho_csv = os.path.join(pasta_config, "releases.csv")
    try:
        releases = pd.read_csv(caminho_csv)
        st.dataframe(releases, hide_index=True, width="stretch")
    except FileNotFoundError:
        st.warning("Arquivo releases.csv não encontrado na pasta config.")

def mostrar_inicio():
    st.header("Visão geral")
    destinos = [
        ("Escopo e hipóteses", "Sequenciador, aceites dos POs e hipóteses do Canvas."),
        ("Orçamento", "Custos previstos e indicadores de valor agregado."),
        ("Riscos e pessoas", "Matriz de riscos, equipes e cadência semanal."),
        ("Decisões", "Causa, análise, decisão, resultado e evidências gerenciais."),
        ("Pull requests", "Propostas de alteração e revisão por repositório."),
        ("Pipelines", "Execuções automatizadas no GitHub Actions."),
        ("Releases", "Versões registradas e situação da homologação."),
    ]
    for i in range(0, len(destinos), 2):
        for coluna, (titulo, descricao) in zip(st.columns(2), destinos[i:i+2]):
            with coluna.container(border=True):
                st.subheader(titulo)
                st.caption(descricao)
                st.page_link(paginas[titulo], label=f"Abrir {titulo.lower()}")


paginas = {
    "Escopo e hipóteses": st.Page(lambda: mostrar(ler_csv("sequenciador.csv"), ler_csv("aceites.csv"), ler_csv("hipoteses.csv")), title="Escopo e hipóteses", url_path="escopo"),
    "Orçamento": st.Page(lambda: mostrar_evm(ler_csv("horas.csv")), title="Orçamento", url_path="orcamento"),
    "Riscos e pessoas": st.Page(mostrar_riscos_pessoas, title="Riscos e pessoas", url_path="riscos"),
    "Decisões": st.Page(mostrar_decisoes, title="Decisões", url_path="decisoes"),
    "Pull requests": st.Page(mostrar_prs, title="Pull requests", url_path="pull-requests"),
    "Pipelines": st.Page(mostrar_ci, title="Pipelines", url_path="pipelines"),
    "Releases": st.Page(mostrar_releases, title="Releases", url_path="releases"),
}
pagina = st.navigation({
    "Painel": [st.Page(mostrar_inicio, title="Visão geral", default=True)],
    "Gestão": [paginas[nome] for nome in ("Escopo e hipóteses", "Orçamento", "Riscos e pessoas", "Decisões")],
    "Engenharia": [paginas[nome] for nome in ("Pull requests", "Pipelines", "Releases")],
})
pagina.run()
