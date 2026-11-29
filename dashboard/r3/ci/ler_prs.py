"""Leitor de PRs (A3). Lê GitHub_API-PRs-*.json de analytics-raw-data/<repo>/."""
import json
import re
from datetime import datetime
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parents[3] / "analytics-raw-data"
PADRAO_ISO = re.compile(r"(\d{4}-\d{2}-\d{2}-\d{2}-\d{2}-\d{2})\.json$")
PADRAO_LEGADO = re.compile(r"(\d{2}-\d{2}-\d{4}-\d{2}-\d{2}-\d{2})\.json$")


def identificar_data(arquivo: Path) -> tuple[datetime, str]:
    correspondencia = PADRAO_ISO.search(arquivo.name)
    if correspondencia:
        texto = correspondencia.group(1)
        return datetime.strptime(texto, "%Y-%m-%d-%H-%M-%S"), texto
    correspondencia = PADRAO_LEGADO.search(arquivo.name)
    if correspondencia:
        texto = correspondencia.group(1)
        primeiro, segundo, ano, hora, minuto, segundo_hora = map(int, texto.split("-"))
        if primeiro > 12:
            dia, mes = primeiro, segundo
        else:
            mes, dia = primeiro, segundo
        return datetime(ano, mes, dia, hora, minuto, segundo_hora), texto
    return datetime.min, arquivo.stem

def ultima_captura(repo_dir: Path):
    arquivos = list(repo_dir.glob("GitHub_API-PRs-*.json"))
    return max(arquivos, key=lambda arquivo: identificar_data(arquivo)[0], default=None)

def resumir(repo_dir: Path) -> dict | None:
    arquivo = ultima_captura(repo_dir)
    if arquivo is None:
        return None
    dados = json.loads(arquivo.read_text(encoding="utf-8"))
    _, coleta = identificar_data(arquivo)
    if isinstance(dados, dict) and "summary_counts" in dados:
        contagens = dados["summary_counts"]
        return {
            "repositorio": repo_dir.name,
            "coleta": coleta,
            "total": int(contagens["total"]),
            "abertos": int(contagens["open"]),
            "fechados_sem_merge": int(contagens["closed_without_merge"]),
            "mergeados": int(contagens["merged"]),
            "com_revisao": int(contagens["with_review"]),
        }
    prs = dados
    return {
        "repositorio": repo_dir.name,
        "coleta": coleta,
        "total": len(prs),
        "abertos": sum(p["state"] == "OPEN" for p in prs),
        "fechados_sem_merge": sum(p["state"] == "CLOSED" and not p.get("mergedAt") for p in prs),
        "mergeados": sum(bool(p.get("mergedAt")) for p in prs),
        "com_revisao": sum(bool(p.get("reviews")) for p in prs),
    }

def tabela() -> pd.DataFrame:
    linhas = [r for r in (resumir(d) for d in sorted(PASTA.iterdir()) if d.is_dir()) if r]
    return pd.DataFrame(linhas)

if __name__ == "__main__":
    print(tabela().to_string(index=False) or "Nenhuma captura de PRs encontrada.")
