"""Leitor de CI/CD (A2) para capturas GitHub Actions."""
from datetime import datetime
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
            candidatos.append((datetime.strptime(m.group(1), "%m-%d-%Y-%H-%M-%S"), arq))
    if not candidatos:
        return None
    return max(candidatos, key=lambda c: c[0])


def carregar_runs(arquivo: Path) -> list[dict]:
    dados = json.loads(arquivo.read_text(encoding="utf-8"))
    return dados if isinstance(dados, list) else dados.get("workflow_runs", [])


def assinatura_fontes() -> tuple[tuple[str, int, int], ...]:
    """Fingerprinta as capturas para invalidar o cache quando arquivos mudarem."""
    if not PASTA.exists():
        return ()
    return tuple(
        (str(arq.relative_to(PASTA)), arq.stat().st_mtime_ns, arq.stat().st_size)
        for arq in sorted(PASTA.glob("**/GitHub_API-Runs-*.json"))
    )


def _tentativa(run: dict) -> int:
    try:
        tentativa = int(run.get("run_attempt") or 1)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"run_attempt inválido no run {run.get('id')!r}") from exc
    if tentativa < 1:
        raise ValueError(f"run_attempt inválido no run {run.get('id')!r}")
    return tentativa


def _agrupar_runs(runs: list[dict]) -> list[dict]:
    por_id: dict[str, list[dict]] = {}
    for run in runs:
        run_id = run.get("id")
        if run_id is None:
            raise ValueError("Captura de GitHub Actions contém run sem id")
        por_id.setdefault(str(run_id), []).append(run)

    grupos = []
    for run_id, tentativas in por_id.items():
        primeira = next((r for r in tentativas if _tentativa(r) == 1), None)
        atual = max(tentativas, key=_tentativa)
        grupos.append({
            "id": run_id,
            "primeira": primeira,
            "atual": atual,
            "tentativa_atual": _tentativa(atual),
        })
    return grupos


def _resumir_grupos(grupos: list[dict]) -> dict:
    primeiras = [grupo["primeira"] for grupo in grupos if grupo["primeira"] is not None]
    sucessos = sum(r.get("conclusion") == "success" for r in primeiras)
    quebras = sum(r.get("conclusion") == "failure" for r in primeiras)
    cancelados = sum(r.get("conclusion") == "cancelled" for r in primeiras)
    base = sucessos + quebras
    return {
        "execucoes": len(grupos),
        "sucessos": sucessos,
        "quebras": quebras,
        "cancelados": cancelados,
        "reexecucoes": sum(g["tentativa_atual"] > 1 for g in grupos),
        "sem_dado_1a_tentativa": len(grupos) - len(primeiras),
        "taxa_%": round(sucessos / base * 100, 1) if base else None,
    }


def resumir(repo_dir: Path) -> dict | None:
    captura = ultima_captura(repo_dir)
    if captura is None:
        return None

    timestamp, arquivo = captura
    coleta = timestamp.strftime("%m-%d-%Y-%H-%M-%S")
    runs = carregar_runs(arquivo)
    grupos = _agrupar_runs(runs)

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

    def grupos_com(predicado):
        return [g for g in grupos if predicado(g["atual"])]

    def na_main(r):
        return r.get("head_branch") == "main" and r.get("event") in ("push", "workflow_run")

    def cd_manual(r):
        return papel(r) == "CD" and r.get("event") == "workflow_dispatch"

    ci_main = _resumir_grupos(grupos_com(lambda r: papel(r) == "CI" and na_main(r)))
    cd_main = _resumir_grupos(grupos_com(lambda r: papel(r) == "CD" and na_main(r)))
    cd_man = _resumir_grupos(grupos_com(cd_manual))
    pr = _resumir_grupos(grupos_com(lambda r: r.get("event") == "pull_request"))

    por_workflow: dict[str, list[dict]] = {}
    for grupo in grupos:
        workflow = (grupo["atual"].get("name") or "").strip() or "Workflow sem nome"
        por_workflow.setdefault(workflow, []).append(grupo)
    detalhe_workflows = [
        {"workflow": workflow, **_resumir_grupos(workflow_grupos)}
        for workflow, workflow_grupos in sorted(por_workflow.items())
    ]

    por_evento = {}
    for grupo in grupos:
        r = grupo["atual"]
        ev = r.get("event") or "desconhecido"
        if ev == "push":
            ref = r.get("head_branch") or r.get("ref") or ""
            branch = ref.replace("refs/heads/", "") if ref else "desconhecido"
            chave = f"push ({branch})"
        else:
            chave = ev

        por_evento.setdefault(chave, []).append(grupo)
    detalhe_eventos = [
        {"evento": evento, **_resumir_grupos(evento_grupos)}
        for evento, evento_grupos in sorted(por_evento.items())
    ]

    total = _resumir_grupos(grupos)
    return {
        "repositorio": nome_repo(repo_dir),
        "coleta": coleta,
        **total,
        "taxa_sucesso_%": total["taxa_%"],
        "ci_main_execucoes": ci_main["execucoes"],
        "ci_main_quebras": ci_main["quebras"],
        "ci_main_taxa_%": ci_main["taxa_%"],
        "ci_main_sem_1a_tentativa": ci_main["sem_dado_1a_tentativa"],
        "cd_main_execucoes": cd_main["execucoes"],
        "cd_main_quebras": cd_main["quebras"],
        "cd_main_taxa_%": cd_main["taxa_%"],
        "cd_main_sem_1a_tentativa": cd_main["sem_dado_1a_tentativa"],
        "cd_manual_execucoes": cd_man["execucoes"],
        "cd_manual_sem_1a_tentativa": cd_man["sem_dado_1a_tentativa"],
        "cd_manual_taxa_%": cd_man["taxa_%"],
        "pr_execucoes": pr["execucoes"],
        "pr_quebras": pr["quebras"],
        "pr_sem_1a_tentativa": pr["sem_dado_1a_tentativa"],
        "pr_taxa_%": pr["taxa_%"],
        "detalhe_workflows": detalhe_workflows,
        "detalhe_eventos": detalhe_eventos,
    }


def tabela() -> pd.DataFrame:
    if not PASTA.exists():
        return pd.DataFrame()
    linhas = [r for r in (resumir(d) for d in sorted(PASTA.iterdir()) if d.is_dir()) if r]
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    print(tabela().to_string(index=False) or "Nenhuma captura de CI/CD encontrada.")