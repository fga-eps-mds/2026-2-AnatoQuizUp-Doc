"""Painel de qualidade do R3 (E4)."""
import json
from datetime import datetime
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
REGISTRO_JEST = RAIZ / "coletas-r3" / "jest" / "Quiz-Service" / "jest-coverage-Quiz-Service-11-28-2026-14-17-30.json"
QRAPIDS = RAIZ / "dashboard" / "config" / "qrapids.csv"
SONAR_PASTA = RAIZ / "analytics-raw-data"
NOMES_REPOSITORIOS = {
    "web": "Web",
    "bff": "BFF",
    "quiz-service": "Quiz-Service",
    "usuario-service": "Usuario-Service",
    "chatbotosce": "ChatbotOSCE",
}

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
    """Retorna a tabela do qrapids.csv."""
    return pd.read_csv(QRAPIDS)


def sonar_metricas(meta_cobertura: float | None = None) -> pd.DataFrame:
    """Cruza as métricas Q-Rapids com a captura SonarCloud mais recente por repositório."""
    hierarquia = pd.read_csv(QRAPIDS, dtype=str)
    linhas = []
    if not SONAR_PASTA.exists():
        return pd.DataFrame()

    for pasta in sorted(p for p in SONAR_PASTA.iterdir() if p.is_dir()):
        capturas = []
        for arquivo in pasta.glob("fga-eps-mds-*.json"):
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
            if "project_measures" not in dados:
                continue
            timestamp = dados.get("timestamp")
            if not timestamp:
                raise ValueError(f"Captura Sonar sem timestamp: {arquivo}")
            try:
                coletado_em = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError(f"Timestamp Sonar inválido em {arquivo}: {timestamp}") from exc
            capturas.append((coletado_em, arquivo, dados))
        if not capturas:
            continue

        coletado_em, _, dados = max(capturas, key=lambda captura: captura[0])
        medidas = {
            medida["metric"]: medida.get("value")
            for medida in dados["project_measures"]
            if medida.get("metric")
        }
        for _, metrica in hierarquia.iterrows():
            valor = medidas.get(metrica["metrica"])
            try:
                valor_num = float(valor) if valor is not None else None
            except (TypeError, ValueError) as exc:
                raise ValueError(
                    f"Valor Sonar inválido para {metrica['metrica']}: {valor!r}"
                ) from exc

            if metrica["metrica"] == "coverage" and meta_cobertura is not None and valor_num is not None:
                diferenca = valor_num - meta_cobertura
                status = "Meta atingida" if diferenca >= 0 else "Abaixo da meta"
                contribuicao = (
                    f"A favor (+{diferenca:.1f} p.p.)"
                    if diferenca >= 0
                    else f"Contra ({diferenca:.1f} p.p.)"
                )
                meta = f"{meta_cobertura:g}% (R3)"
            elif valor is None:
                status = "Métrica indisponível"
                contribuicao = "—"
                meta = "Indisponível"
            else:
                status = "Sem meta aprovada"
                contribuicao = "—"
                meta = "—"

            linhas.append({
                "repositorio": NOMES_REPOSITORIOS.get(pasta.name.lower(), pasta.name),
                "captura_utc": coletado_em.isoformat(timespec="seconds"),
                "commit": dados.get("commit"),
                "metrica": metrica["metrica"],
                "valor": valor if valor is not None else "Indisponível",
                "meta": meta,
                "aspecto": metrica["aspecto"],
                "subcaracteristica": metrica["subcaracteristica"],
                "status": status,
                "contribuicao": contribuicao,
            })
    return pd.DataFrame(linhas)


def sistema_resultados():
    """Resultado de teste de sistema (contrato em dashboard/config/resultados_sistema.json)."""
    return json.loads((RAIZ / "dashboard" / "config" / "resultados_sistema.json").read_text(encoding="utf-8"))

def registros_jest():
    """Todos os registros de cobertura em coletas-r3/jest/, um por repositório e nível."""
    linhas = []
    for arquivo in sorted((RAIZ / "coletas-r3" / "jest").rglob("*.json")):
        d = json.loads(arquivo.read_text(encoding="utf-8"))
        if "repositorio" not in d or "total" not in d:
            continue
        t = d["total"]
        linhas.append({
            "Repositório": d["repositorio"],
            "Nível": d.get("nivel", "completo"),
            "Commit": d["commit"],
            "Linhas (%)": t["lines"]["pct"],
            "Instruções (%)": t["statements"]["pct"],
            "Funções (%)": t["functions"]["pct"],
            "Ramificações (%)": t["branches"]["pct"],
            "Gerado em": d["gerado_em"],
        })
    return pd.DataFrame(linhas)