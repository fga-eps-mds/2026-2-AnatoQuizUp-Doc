"""Leitor de CI/CD (A2). Lê GitHub_API-Runs-*.json de analytics-raw-data/<repo>/.

Regras (registrar em dashboard/r3/CONTRATOS.md):
- Captura: a mais recente pelo timestamp do nome do arquivo (não pelo mtime).
- Execução: run distinto identificado por "id"; conta a primeira tentativa.
- Quebra: conclusion == "failure" na primeira tentativa.
- Reexecução: run_attempt > 1, em coluna própria.
- Taxa de sucesso: sucessos / (sucessos + falhas), cancelados fora da base.
"""
import json
import re
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parents[3] / "analytics-raw-data"
PADRAO = re.compile(r"GitHub_API-Runs-.*-(\d{2}-\d{2}-\d{4}-\d{2}-\d{2}-\d{2})\.json$")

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
    for arq in repo_dir.glob("GitHub_API-Runs-*.json"):
        m = PADRAO.search(arq.name)
        if m:
            candidatos.append((m.group(1), arq))
    if not candidatos:
        return None
    # ordena pelo timestamp do nome (MM-DD-YYYY-HH-MM-SS)
    return max(candidatos, key=lambda c: c[0])


def carregar_runs(arquivo: Path) -> list[dict]:
    dados = json.loads(arquivo.read_text(encoding="utf-8"))
    return dados if isinstance(dados, list) else dados.get("workflow_runs", [])

def resumir(repo_dir: Path) -> dict | None:
    captura = ultima_captura(repo_dir)
    if captura is None:
        return None

    coleta, arquivo = captura
    runs = carregar_runs(arquivo)

    primeira = [r for r in runs if int(r.get("run_attempt") or 1) == 1]
    reexec = [r for r in runs if int(r.get("run_attempt") or 1) > 1]

    sucesso = sum(r.get("conclusion") == "success" for r in primeira)
    falha = sum(r.get("conclusion") == "failure" for r in primeira)
    cancelado = sum(r.get("conclusion") == "cancelled" for r in primeira)
    base = sucesso + falha

    # --- INÍCIO DA NOVA SEÇÃO (SEGREGAÇÃO POR PAPEL E BRANCH) ---
    
    def papel(r):
        nome = (r.get("name") or "").strip()
        if nome.startswith("CI -"):
            return "CI"
        if nome.startswith("CD -"):
            return "CD"
        if nome.startswith("TCC"):
            return "TCC"
        if nome.lower().startswith("export"):
            return "Export"
        return "Outros"

    def na_main(r):
        # Agora captura push na main e o workflow_run (que roda após a CI terminar)
        return r.get("head_branch") == "main" and r.get("event") in ("push", "workflow_run")

    def cd_manual(r):
        # Captura o CD que foi disparado manualmente (botão "Run workflow" no GitHub)
        return papel(r) == "CD" and r.get("event") == "workflow_dispatch"

    def taxa(lista):
        s = sum(r.get("conclusion") == "success" for r in lista)
        f = sum(r.get("conclusion") == "failure" for r in lista)
        return {
            "execucoes": len(lista),
            "sucessos": s,
            "quebras": f,
            "taxa_%": round(s / (s + f) * 100, 1) if (s + f) else None,
        }

    ci_main = taxa([r for r in primeira if papel(r) == "CI" and na_main(r)])
    cd_main = taxa([r for r in primeira if papel(r) == "CD" and na_main(r)])
    cd_man = taxa([r for r in primeira if cd_manual(r)])
    pr = taxa([r for r in primeira if r.get("event") == "pull_request"])

    # Detalhamento por evento
    por_evento = {}
    for r in primeira:
        ev = r.get("event") or "desconhecido"
        concl = r.get("conclusion")

        if ev == "push":
            ref = r.get("head_branch") or r.get("ref") or ""
            branch = ref.replace("refs/heads/", "") if ref else "desconhecido"
            chave = f"push ({branch})"
        else:
            chave = ev

        por_evento.setdefault(chave, {"execucoes": 0, "sucessos": 0, "quebras": 0, "taxa_sucesso_%": None})

        por_evento[chave]["execucoes"] += 1
        if concl == "success":
            por_evento[chave]["sucessos"] += 1
        elif concl == "failure":
            por_evento[chave]["quebras"] += 1

        ev_base = por_evento[chave]["sucessos"] + por_evento[chave]["quebras"]
        if ev_base > 0:
            por_evento[chave]["taxa_sucesso_%"] = round((por_evento[chave]["sucessos"] / ev_base) * 100, 1)

    # --- FIM DA NOVA SEÇÃO ---

    return {
        "repositorio": nome_repo(repo_dir),
        "coleta": coleta,
        "execucoes": len(primeira),
        "sucessos": sucesso,
        "quebras": falha,
        "cancelados": cancelado,
        "reexecucoes": len(reexec),
        "taxa_sucesso_%": round(sucesso / base * 100, 1) if base else None,

        # Novas chaves de detalhamento
        "ci_main_execucoes": ci_main["execucoes"],
        "ci_main_quebras": ci_main["quebras"],
        "ci_main_taxa_%": ci_main["taxa_%"],
        "cd_main_execucoes": cd_main["execucoes"],
        "cd_main_quebras": cd_main["quebras"],
        "cd_main_taxa_%": cd_main["taxa_%"],
        "cd_manual_execucoes": cd_man["execucoes"],
        "cd_manual_taxa_%": cd_man["taxa_%"],
        "pr_execucoes": pr["execucoes"],
        "pr_quebras": pr["quebras"],
        "pr_taxa_%": pr["taxa_%"],

        "detalhe_eventos": por_evento
    }

def tabela() -> pd.DataFrame:
    linhas = [r for r in (resumir(d) for d in sorted(PASTA.iterdir()) if d.is_dir()) if r]
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    print(tabela().to_string(index=False) or "Nenhuma captura de CI/CD encontrada.")