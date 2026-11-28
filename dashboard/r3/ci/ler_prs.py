"""Leitor de PRs (A3). Lê GitHub_API-PRs-*.json de analytics-raw-data/<repo>/.

Regras (registrar em dashboard/r3/CONTRATOS.md):
- Captura: a mais recente pelo timestamp do nome do arquivo.
- Nomes de repositório normalizados (web = Web).
- Taxa de merge: mergeados / (mergeados + fechados_sem_merge). Abertos ficam fora.
"""
import json
import re
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parents[3] / "analytics-raw-data"
PADRAO = re.compile(r"GitHub_API-PRs-.*-(\d{2}-\d{2}-\d{4}-\d{2}-\d{2}-\d{2})\.json$")

NOMES = {
    "web": "Web",
    "bff": "BFF",
    "quiz-service": "Quiz-Service",
    "usuario-service": "Usuario-Service",
    "chatbotosce": "ChatbotOSCE",
}


def nome_repo(pasta: Path) -> str:
    return NOMES.get(pasta.name.lower(), pasta.name)


def ultima_captura(repo_dir: Path):
    candidatos = []
    for arq in repo_dir.glob("GitHub_API-PRs-*.json"):
        m = PADRAO.search(arq.name)
        if m:
            candidatos.append((m.group(1), arq))
    if not candidatos:
        return None
    return max(candidatos, key=lambda c: c[0])


def resumir(repo_dir: Path) -> dict | None:
    captura = ultima_captura(repo_dir)
    if captura is None:
        return None

    coleta, arquivo = captura
    prs = json.loads(arquivo.read_text(encoding="utf-8"))

    abertos = sum(p["state"] == "OPEN" for p in prs)
    mergeados = [p for p in prs if p.get("mergedAt")]

    fechados_sem_merge = sum(p["state"] == "CLOSED" and not p.get("mergedAt") for p in prs)
    base_merge = len(mergeados) + fechados_sem_merge

    return {
        "repositorio": nome_repo(repo_dir),
        "coleta": coleta,
        "total": len(prs),
        "abertos": abertos,
        "fechados_sem_merge": fechados_sem_merge,
        "mergeados": len(mergeados),
        "com_revisao": sum(bool(p.get("reviews")) for p in prs),
        "taxa_merge_%": round(len(mergeados) / base_merge * 100, 1) if base_merge else None,
    }


def tabela() -> pd.DataFrame:
    linhas = []
    for d in sorted(PASTA.iterdir()):
        if d.is_dir():
            r = resumir(d)
            if r:
                linhas.append(r)
    df = pd.DataFrame(linhas)
    # um repositório pode ter pastas 'web' e 'Web'; fica a captura mais recente
    if not df.empty:
        df = df.sort_values("coleta").drop_duplicates("repositorio", keep="last")
    return df


if __name__ == "__main__":
    print(tabela().to_string(index=False) or "Nenhuma captura de PRs encontrada.")