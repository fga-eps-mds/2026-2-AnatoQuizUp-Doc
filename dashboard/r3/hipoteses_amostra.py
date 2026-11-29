"""Calcula as métricas do Canvas em uma amostra local, controlada e sintética.

O objetivo é verificar as fórmulas e a capacidade de coleta. Os resultados não
representam comportamento real de estudantes nem validam hipóteses de negócio.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path


UTC = timezone.utc
INICIO = datetime(2026, 9, 28, tzinfo=UTC)
FIM = datetime(2026, 10, 26, tzinfo=UTC)
SEMANA_2 = INICIO + timedelta(days=7)
SEMANA_3 = SEMANA_2 + timedelta(days=7)


def instante(valor: str) -> datetime:
    return datetime.fromisoformat(valor.replace("Z", "+00:00"))


TENTATIVAS = [
    {"usuario": "u01", "inicio": "2026-09-28T10:00:00Z", "conclusao": "2026-09-28T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u02", "inicio": "2026-09-29T10:00:00Z", "conclusao": "2026-09-29T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u03", "inicio": "2026-09-30T10:00:00Z", "conclusao": "2026-09-30T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u04", "inicio": "2026-10-01T10:00:00Z", "conclusao": "2026-10-01T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u05", "inicio": "2026-10-02T10:00:00Z", "conclusao": "2026-10-02T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u01", "inicio": "2026-10-05T10:00:00Z", "conclusao": "2026-10-05T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u02", "inicio": "2026-10-06T10:00:00Z", "conclusao": "2026-10-06T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u06", "inicio": "2026-10-22T10:00:00Z", "conclusao": "2026-10-22T10:20:00Z", "status": "CONCLUIDA"},
    {"usuario": "u07", "inicio": "2026-10-10T10:00:00Z", "conclusao": None, "status": "EM_ANDAMENTO"},
    {"usuario": "u08", "inicio": "2026-10-11T10:00:00Z", "conclusao": None, "status": "EM_ANDAMENTO"},
]


TOPICOS = [
    {"tema": "Anatomia", "respostas": 20, "erros": 8},
    {"tema": "Osteologia", "respostas": 20, "erros": 12},
    {"tema": "Neurologia", "respostas": 20, "erros": 4},
]


EVENTOS_GAMIFICACAO = {
    "xp": {"u01", "u02", "u03", "u04", "u05", "u06"},
    "moedas": {"u01", "u02", "u03", "u04", "u05"},
    "missoes": {"u01", "u02", "u03", "u04"},
    "loja": {"u01", "u02", "u03"},
}


def percentual(numerador: int, denominador: int) -> float | None:
    return round(numerador * 100 / denominador, 2) if denominador else None


def gerar_atribuicoes() -> list[dict[str, str | None]]:
    atribuicoes = []
    for indice in range(1, 11):
        usuario = f"u{indice:02d}"
        atribuicoes.append({
            "usuario": usuario,
            "lista": "l01",
            "prazo": "2026-10-15T23:59:59Z",
            "submissao": "2026-10-15T18:00:00Z" if indice <= 8 else "2026-10-16T10:00:00Z",
        })
        atribuicoes.append({
            "usuario": usuario,
            "lista": "l02",
            "prazo": "2026-10-20T23:59:59Z",
            "submissao": "2026-10-20T18:00:00Z" if indice <= 7 else None,
        })
    return atribuicoes


def calcular() -> dict:
    concluidas = [registro for registro in TENTATIVAS if registro["status"] == "CONCLUIDA"]

    ativos_semana_1 = {
        registro["usuario"]
        for registro in concluidas
        if INICIO <= instante(registro["conclusao"]) < SEMANA_2
    }
    ativos_semana_2 = {
        registro["usuario"]
        for registro in concluidas
        if SEMANA_2 <= instante(registro["conclusao"]) < SEMANA_3
    }
    retornaram_semana = ativos_semana_1 & ativos_semana_2

    primeiras = {}
    for registro in concluidas:
        conclusao = instante(registro["conclusao"])
        primeiras[registro["usuario"]] = min(primeiras.get(registro["usuario"], conclusao), conclusao)
    elegiveis = {usuario: primeira for usuario, primeira in primeiras.items() if primeira + timedelta(days=7) <= FIM}
    retornaram_sete_dias = {
        usuario
        for usuario, primeira in elegiveis.items()
        if any(
            registro["usuario"] == usuario
            and primeira + timedelta(hours=24) <= instante(registro["conclusao"]) <= primeira + timedelta(days=7)
            for registro in concluidas
        )
    }

    atribuicoes = gerar_atribuicoes()
    entregues_no_prazo = sum(
        registro["submissao"] is not None
        and instante(registro["submissao"]) <= instante(registro["prazo"])
        for registro in atribuicoes
    )

    topicos = sorted(
        [
            {
                **registro,
                "taxa_erro_percentual": percentual(registro["erros"], registro["respostas"]),
            }
            for registro in TOPICOS
        ],
        key=lambda registro: registro["taxa_erro_percentual"],
        reverse=True,
    )

    estudantes_ativos = {registro["usuario"] for registro in concluidas}
    gamificacao = {
        recurso: {
            "usuarios": len(usuarios & estudantes_ativos),
            "taxa_percentual": percentual(len(usuarios & estudantes_ativos), len(estudantes_ativos)),
        }
        for recurso, usuarios in EVENTOS_GAMIFICACAO.items()
    }
    gamificacao.update({
        "ranking": {"usuarios": None, "taxa_percentual": None},
        "avatar": {"usuarios": None, "taxa_percentual": None},
    })

    return {
        "metadados": {
            "natureza": "amostra local controlada e sintética; não representa uso real",
            "gerada_em": "2026-11-28",
            "janela_eventos": "2026-09-28T00:00:00Z/2026-10-26T00:00:00Z",
            "quiz_service_sha": "180f16a1807ead4a393fc21ea80c8853f4f9e898",
            "web_homologacao_referencia_sha": "c1ba8d5caf0f5b828534383c964ea52ee4e87483",
        },
        "metricas": {
            "quizzes_concluidos": {
                "iniciados": len(TENTATIVAS),
                "concluidos": len(concluidas),
                "taxa_percentual": percentual(len(concluidas), len(TENTATIVAS)),
            },
            "retorno_semanal": {
                "ativos_semana_inicial": len(ativos_semana_1),
                "retornaram_na_semana_seguinte": len(retornaram_semana),
                "taxa_percentual": percentual(len(retornaram_semana), len(ativos_semana_1)),
            },
            "retorno_sete_dias": {
                "elegiveis": len(elegiveis),
                "retornaram": len(retornaram_sete_dias),
                "taxa_percentual": percentual(len(retornaram_sete_dias), len(elegiveis)),
            },
            "listas_no_prazo": {
                "atribuicoes_elegiveis": len(atribuicoes),
                "entregues_no_prazo": entregues_no_prazo,
                "taxa_percentual": percentual(entregues_no_prazo, len(atribuicoes)),
            },
            "topicos_maior_erro": topicos,
            "gamificacao": {
                "estudantes_ativos": len(estudantes_ativos),
                "recursos": gamificacao,
                "cobertura_completa": False,
            },
        },
        "lacunas": [
            "Não existe evento que identifique uma revisão de questão.",
            "Não existe histórico editorial com decisão, responsável e data.",
            "Ranking e alteração de avatar não possuem telemetria de uso no schema consultado.",
            "A ordenação de temas não substitui a confirmação de interpretação por um professor.",
        ],
    }


def main() -> None:
    esperado_path = Path(__file__).resolve().parents[1] / "config" / "hipoteses-amostra-controlada.json"
    esperado = json.loads(esperado_path.read_text(encoding="utf-8"))
    calculado = calcular()
    if calculado != esperado:
        raise AssertionError("O resultado calculado diverge do JSON versionado da amostra controlada.")
    print("Amostra controlada conferida: 4 métricas completas, 2 parciais e 2 indisponíveis.")


if __name__ == "__main__":
    main()
