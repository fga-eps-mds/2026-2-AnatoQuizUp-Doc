"""Ponto de integração dos painéis do Dashboard R3."""
from datetime import date, datetime, timedelta
import json
from pathlib import Path
import unicodedata

import pandas as pd
import streamlit as st

from r3.evm import calcular
from r3.escopo.painel import mostrar

DASHBOARD = Path(__file__).resolve().parent.parent
CONFIG = DASHBOARD / "config"


@st.cache_data(ttl=300)
def ler_csv(nome):
    return pd.read_csv(CONFIG / nome)


def estimar_horas_retrospectivas(inicio, fim, integrantes, horas_semanais):
    """Estima esforço proporcional ao período quando não houve apontamento."""
    if fim < inicio:
        return 0.0
    semanas = ((fim - inicio).days + 1) / 7
    return float(integrantes) * float(horas_semanais) * semanas


def _nome_normalizado(nome):
    texto = unicodedata.normalize("NFKD", str(nome))
    return " ".join(
        "".join(ch for ch in texto if not unicodedata.combining(ch))
        .casefold().split()
    )


def aplicar_horas_realizadas_r3(pessoas, horas):
    """Substitui a capacidade realizada da R3 pelas horas registradas."""
    resultado = pessoas.copy()
    resultado["capacidade_realizada"] = pd.to_numeric(
        resultado["capacidade_realizada"], errors="coerce",
    ).astype("Float64")
    horas_por_nome = (
        horas.assign(horas=pd.to_numeric(horas["horas"], errors="coerce"))
        .groupby("integrante", as_index=False)["horas"].sum()
    )
    registros = [
        (_nome_normalizado(linha.integrante), float(linha.horas))
        for linha in horas_por_nome.itertuples()
    ]
    for indice, linha in resultado.loc[resultado["periodo"] == "R3"].iterrows():
        tokens = set(_nome_normalizado(linha["integrante"]).split())
        encontrados = [valor for nome, valor in registros if tokens <= set(nome.split())]
        resultado.at[indice, "capacidade_realizada"] = encontrados[0] if len(encontrados) == 1 else pd.NA
    return resultado


def mostrar_evm(horas):
    st.markdown('<span id="evm"></span>', unsafe_allow_html=True)
    st.header("EVM Ágil")
    caminho_metas = CONFIG / "metas.json"
    metas = json.loads(caminho_metas.read_text(encoding="utf-8")) if caminho_metas.exists() else {}
    baselines = metas.get("releases", {})
    estimativas_config = json.loads((CONFIG / "estimativas-horas.json").read_text(encoding="utf-8"))
    custo_hora = float(estimativas_config["custo_hora"])
    corte = datetime.fromisoformat(metas["data_corte"]).date() if metas.get("data_corte") else date(2026, 11, 30)
    with st.expander("Legenda dos indicadores de orçamento"):
        st.markdown(
            "**EVM** — gestão do valor agregado. **BAC** — orçamento total. "
            "**PPC** — percentual planejado. **APC** — percentual concluído. "
            "**PV** — valor planejado. **EV** — valor agregado pelo trabalho concluído. "
            "**AC** - custo realizado: R3 pelas horas informadas na aba Horas (× R$ 25,19); R1 e R2 por estimativa retrospectiva (estimativas-horas.json). "
            "**SPI** — índice de desempenho de prazo (EV/PV). "
            "**CPI** - índice aproximado de desempenho de custo (EV/AC). "
            "**SV** - desvio de prazo em valor (EV - PV). **CV** - desvio aproximado de custo (EV - AC)."
        )
        st.caption("Fonte: plano de custos v2.1 e gestao.json. Data de corte: metas.json quando disponível.")
    st.caption("R1: 6 de 11 itens em 27/09, conforme docs/dashboards.md. Contagem de itens é uma aproximação sem pontos.")
    horas = horas.assign(semana=pd.to_datetime(horas["semana"], errors="coerce").dt.date)
    escopos = json.loads((CONFIG / "evm-escopo.json").read_text(encoding="utf-8-sig"))
    totais = []
    estimativas = []
    for nome, release in baselines.items():
        inicio, fim = date.fromisoformat(release["inicio"]), date.fromisoformat(release["fim"])
        concluidos, total = (6, 11) if nome == "R1" and corte >= date(2026, 9, 27) else (0, 0)
        corte_release = min(corte, fim)
        if nome in escopos:
            escopo = escopos[nome]
            corte_release = min(corte_release, date.fromisoformat(escopo["corte"]))
            itens = escopo["itens"]
            total = len(itens)
            if escopo.get("implementadas") is not None:
                concluidos = int(escopo["implementadas"])
            else:
                concluidos = sum(
                    pd.Timestamp(fechamento).tz_convert("America/Sao_Paulo").date() <= corte_release
                    for fechamento in itens.values() if fechamento
                )
        amostra = horas.loc[horas["semana"].map(lambda semana: pd.notna(semana) and inicio <= semana <= corte_release).astype(bool)]
        valores = pd.to_numeric(amostra["horas"], errors="coerce").dropna().tolist()
        premissa = estimativas_config["premissas"][nome]
        integrantes = int(premissa["integrantes"])
        horas_semanais = float(premissa["horas_semanais_por_integrante"])
        if nome in {"R1", "R2"}:
            horas_estimadas = estimar_horas_retrospectivas(
                inicio, corte_release, integrantes, horas_semanais,
            )
            valores_calculo = [horas_estimadas] if horas_estimadas else []
        else:
            horas_estimadas = sum(valores)
            valores_calculo = valores
        estimativas.append({
            "Release": nome,
            "Horas consideradas": round(horas_estimadas, 2),
            "Custo aproximado (R$)": round(horas_estimadas * custo_hora, 2),
        })
        if nome == "R3":
            exportado = pd.read_csv(CONFIG / "evm-agil.csv")
            linha = exportado[(exportado["Release"] == "R3") & exportado["SPI"].notna()].iloc[-1]
            registro = {
                "Release": nome,
                "Corte": corte_release.strftime("%d/%m/%Y"),
                "US implementadas / US planejadas": f"{concluidos}/{total}" if total else "Indisponível",
                **calcular(
                    release, corte_release, concluidos, total,
                    valores_calculo, custo_hora,
                ),
                "Método": "EVM por release; AC da planilha",
            }
            ac_planilha = float(linha["AC (R$)"])
            registro["AC"] = ac_planilha
            registro["CPI"] = registro["EV"] / ac_planilha
            registro["CV"] = registro["EV"] - ac_planilha
            estimativas[-1]["Custo aproximado (R$)"] = round(ac_planilha, 2)
        else:
            registro = {
                "Release": nome,
                "Corte": corte_release.strftime("%d/%m/%Y"),
                "US implementadas / US planejadas": f"{concluidos}/{total}" if total else "Indisponível",
                **calcular(
                    release, corte_release, concluidos, total,
                    valores_calculo, custo_hora,
                ),
                "Método": "US (método do R2)",
            }
        totais.append(registro)
    dados = pd.DataFrame(totais).set_index("Release")
    st.caption("US = história de usuário. R2 e R3 usam as US vinculadas abaixo. Na R1, a fração vem do registro histórico de itens do escopo.")
    st.subheader("Valor planejado, valor agregado e custo aproximado")
    comparacao = dados[["PV", "EV", "AC"]].rename(columns={
        "PV": "Planejado", "EV": "Agregado", "AC": "Custo aproximado",
    })
    st.bar_chart(comparacao, stack=False, y_label="Valor em reais (R$)")
    st.caption("As barras aparecem quando há dados para o indicador.")

    st.subheader("Indicadores por release")
    st.dataframe(dados.round(2).astype("string").fillna("Indisponível"), width="stretch")
    st.caption(
        "O cálculo de R2 e R3 é uma estimativa para o recorte identificado, com itens de peso igual. "
        "R3: AC usa as horas informadas na aba Horas da planilha (apontamento aproximado, sem registro diário). R1 e R2: horas estimadas, conforme estimativas-horas.json."
    )
    with st.expander("Conferência acumulada da planilha AgileEVM"):
        acumulado = pd.DataFrame([{
            "Corte": "S15",
            "PV acumulado (R$)": float(linha["PV (R$)"]),
            "EV acumulado (R$)": float(linha["EV (R$)"]),
            "AC acumulado (R$)": float(linha["AC (R$)"]),
            "SPI": float(linha["SPI"]),
            "CPI": float(linha["CPI"]),
            "SV acumulado (R$)": float(linha["SV (R$)"]),
            "CV acumulado (R$)": float(linha["CV (R$)"]),
        }])
        st.caption(
            "Valores acumulados do projeto até a R3, preservados para a conferência manual da planilha. "
            "Eles não são usados na comparação isolada entre releases."
        )
        st.dataframe(acumulado.round(2), hide_index=True, width="stretch")
    with st.expander("Issues e cortes usados no cálculo"):
        for nome, escopo in escopos.items():
            links = ", ".join(
                f"[#{numero}](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/{numero})"
                for numero in escopo["itens"]
            )
            st.markdown(f"**{nome}** ({escopo['corte']}) · {links}")
    with st.expander("Esforço e custo considerados"):
        st.caption(
            "R1: 11 integrantes × 7 h semanais. R2: 10 integrantes × 7 h semanais. "
            "R3: horas informadas na aba Horas (não estimadas). Leonardo participou somente da R1. "
            "Os valores são aproximados e foram reconstruídos retrospectivamente; não são apontamentos exatos. "
            "Custo aproximado usa R$ 25,19 por hora."
        )
        st.dataframe(pd.DataFrame(estimativas), hide_index=True, width="stretch")
    return totais


def mostrar_riscos_pessoas(horas):
    st.markdown('<span id="riscos"></span>', unsafe_allow_html=True)
    st.header("Riscos, pessoas e cadência")
    config = json.loads((CONFIG / "riscos.json").read_text(encoding="utf-8"))
    tabela = pd.DataFrame(config["riscos"])
    tabela["pontuação"] = (
        tabela["probabilidade"].map(config["pesos_probabilidade"])
        * tabela["impacto"].map(config["pesos_impacto"])
    )
    st.subheader("Acompanhamento dos riscos")
    resumo_riscos = tabela["situacao"].value_counts()
    colunas = st.columns(3)
    colunas[0].metric("Ocorreram", int(resumo_riscos.get("Ocorreu", 0)))
    colunas[1].metric("Não ocorreram", int(resumo_riscos.get("Não ocorreu", 0)))
    colunas[2].metric(
        "Sem evidência conclusiva",
        int(resumo_riscos.get("Sem evidência de ocorrência", 0)),
    )
    matriz = tabela.pivot_table(index="impacto", columns="probabilidade", values="id", aggfunc=", ".join)
    st.caption(
        "Fonte: Plano de Riscos, seção 3. Pontuação = peso da probabilidade × peso do impacto. "
        "A situação foi registrada somente quando havia evidência ou confirmação da equipe."
    )
    st.dataframe(matriz.fillna(""), width="stretch")
    detalhes = tabela[[
        "id", "risco", "categoria", "probabilidade", "impacto", "pontuação",
        "situacao", "ocorrencia", "resposta", "efeito", "evidencia",
    ]].rename(columns={
        "id": "ID", "risco": "Risco", "categoria": "Categoria",
        "probabilidade": "Probabilidade", "impacto": "Impacto",
        "pontuação": "Pontuação", "situacao": "Situação",
        "ocorrencia": "Ocorrência observada", "resposta": "Resposta executada",
        "efeito": "Efeito observado", "evidencia": "Evidência",
    })
    with st.expander("Ocorrências, respostas, efeitos e evidências"):
        st.dataframe(detalhes.fillna("Indisponível"), hide_index=True, width="stretch")

    st.subheader("Equipes e capacidade")
    pessoas = ler_csv("pessoas.csv")
    if pessoas.empty:
        st.info("Squads e capacidade indisponíveis.")
    else:
        for coluna in ["capacidade_prevista", "capacidade_realizada"]:
            pessoas[coluna] = pd.to_numeric(pessoas[coluna], errors="coerce")
        pessoas = aplicar_horas_realizadas_r3(pessoas, horas)
        capacidade = pessoas.groupby("periodo", as_index=False).agg(
            integrantes=("integrante", "nunique"),
            capacidade_prevista=("capacidade_prevista", "sum"),
            capacidade_realizada=("capacidade_realizada", "sum"),
        ).rename(columns={
            "periodo": "Release", "integrantes": "Integrantes",
            "capacidade_prevista": "Capacidade prevista (h)",
            "capacidade_realizada": "Capacidade realizada aproximada (h)",
        })
        st.dataframe(capacidade, hide_index=True, width="stretch")
        st.warning(
            "R1 e R2 usam estimativa retrospectiva de 7 h semanais por integrante. "
            "Na R3, a capacidade realizada vem das horas informadas na planilha; "
            "a capacidade prevista usa 12 h semanais por integrante. "
            "Leonardo participou somente da R1."
        )
        r3 = pessoas.loc[pessoas["periodo"] == "R3", ["squad", "integrante", "papel"]]
        st.markdown("**Composição das squads na R3**")
        st.dataframe(
            r3.rename(columns={"squad": "Squad", "integrante": "Integrante", "papel": "Papel"}),
            hide_index=True,
            width="stretch",
        )
        with st.expander("Capacidade por integrante e release"):
            st.dataframe(pessoas, hide_index=True, width="stretch")

    st.subheader("Cadência semanal")
    st.caption(
        "Cadência = quantidade de issues fechadas por semana no backlog central. "
        "Fechamento não equivale à implementação: na R3, as 13 US funcionais foram implementadas, "
        "mas parte permaneceu aberta aguardando o aceite dos POs. Fonte histórica: docs/dashboard-r2.md."
    )
    historico = {"R1": [0, 0, 0, 0, 1, 3, 12], "R2": [4, 0, 2, 27]}
    inicios = {"R1": date(2026, 8, 10), "R2": date(2026, 9, 28)}
    cadencia_historica = pd.DataFrame([
        {"Release": release, "Semana": inicios[release] + timedelta(weeks=i), "Issues fechadas": numero}
        for release, semanas in historico.items()
        for i, numero in enumerate(semanas)
    ])
    st.dataframe(cadencia_historica, hide_index=True, width="stretch")
    escopo = json.loads((CONFIG / "evm-escopo.json").read_text(encoding="utf-8-sig"))["R3"]
    corte_cadencia = pd.Timestamp(escopo["corte"], tz="America/Sao_Paulo")
    datas = pd.to_datetime(
        [fechamento for fechamento in escopo["itens"].values() if fechamento],
        utc=True,
    ).tz_convert("America/Sao_Paulo")
    semanas = pd.date_range("2026-10-26", "2026-11-23", freq="7D", tz="America/Sao_Paulo")
    cadencia_r3 = pd.DataFrame([{
        "Release": "R3", "Semana": inicio.date(),
        "US fechadas": int(((datas >= inicio) & (datas < inicio + pd.Timedelta(days=7))).sum()),
        "Situação": "Completa" if inicio + pd.Timedelta(days=7) <= corte_cadencia else "Corte parcial",
    } for inicio in semanas])
    st.dataframe(cadencia_r3, hide_index=True, width="stretch")
    st.caption(
        f"Cadência das 13 US funcionais de EP05, EP06 e EP07 até {corte_cadencia:%d/%m/%Y}. "
        f"As 13 US estavam implementadas e o aceite final permanecia em aberto."
    )


def mostrar_decisoes():
    st.markdown('<span id="decisoes"></span>', unsafe_allow_html=True)
    st.header("Decisões gerenciais")
    st.caption(
        "Cada registro apresenta a causa observada, a análise realizada, a decisão adotada "
        "e o resultado verificado, conforme o critério da R3."
    )
    decisoes = ler_csv("decisoes.csv")
    if decisoes.empty:
        st.info("Nenhuma decisão gerencial registrada.")
        return

    colunas = st.columns(3)
    colunas[0].metric("Decisões registradas", len(decisoes))
    colunas[1].metric("Áreas contempladas", decisoes["area"].nunique())
    colunas[2].metric("Concluídas", int((decisoes["status"] == "Concluída").sum()))

    with st.expander("Revisão obrigatória das três propostas da R2"):
        st.caption(
            "O guia determina que uma proposta da R2 só pode entrar nas cinco decisões quando "
            "adoção e resultado estiverem comprovados. Nenhuma das três foi contabilizada automaticamente."
        )
        revisao_r2 = ler_csv("revisao-decisoes-r2.csv")
        st.dataframe(revisao_r2, hide_index=True, width="stretch")

    resumo = decisoes[["id", "data_registro", "area", "titulo", "status"]].rename(columns={
        "id": "ID", "data_registro": "Data do registro", "area": "Área",
        "titulo": "Decisão gerencial", "status": "Situação",
    })
    st.dataframe(resumo, hide_index=True, width="stretch")

    opcoes = decisoes["id"].tolist()
    rotulos = dict(zip(decisoes["id"], decisoes["titulo"]))
    selecionada = st.selectbox(
        "Consultar decisão",
        opcoes,
        format_func=lambda identificador: f"{identificador} — {rotulos[identificador]}",
    )
    registro = decisoes.loc[decisoes["id"] == selecionada].iloc[0]
    st.markdown(f"### {registro['titulo']}")
    st.markdown(f"**Área:** {registro['area']}  \n**Data do registro:** {registro['data_registro']}")
    st.markdown("**Causa observada**")
    st.write(registro["causa"])
    st.markdown("**Análise**")
    st.write(registro["analise"])
    st.markdown("**Decisão adotada**")
    st.write(registro["decisao"])
    st.markdown("**Resultado verificado**")
    st.write(registro["resultado"])
    st.markdown("**Evidências**")
    st.code(registro["evidencia"], language=None)


def mostrar_paineis_gestao():
    horas = ler_csv("horas.csv")
    mostrar(ler_csv("sequenciador.csv"), ler_csv("aceites.csv"), ler_csv("hipoteses.csv"))
    totais = mostrar_evm(horas)
    mostrar_riscos_pessoas(horas)
    mostrar_decisoes()
    return totais
