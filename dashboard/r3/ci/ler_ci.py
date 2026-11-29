"""Leitor de CI/CD (A2). Lê GitHub_API-Runs-*.json de analytics-raw-data/<repo>/."""
import json
import re
from datetime import datetime
from pathlib import Path
import pandas as pd

PASTA = Path(__file__).resolve().parents[3] / "analytics-raw-data"
PADROES_DATA = (
    (re.compile(r"(\d{4}-\d{2}-\d{2}-\d{2}-\d{2}-\d{2})\.json$"), "%Y-%m-%d-%H-%M-%S"),
    (re.compile(r"(\d{2}-\d{2}-\d{4}-\d{2}-\d{2}-\d{2})\.json$"), "%m-%d-%Y-%H-%M-%S"),
)


def identificar_data(arquivo: Path) -> tuple[datetime, str]:
    """Obtém a data da coleta pelo nome, sem depender do mtime do arquivo."""
    for padrao, formato in PADROES_DATA:
        correspondencia = padrao.search(arquivo.name)
        if correspondencia:
            texto = correspondencia.group(1)
            return datetime.strptime(texto, formato), texto
    return datetime.min, arquivo.stem

def ultima_captura(repo_dir: Path):
    # Alguns nomes antigos não têm data no final, então verificamos os dois padrões
    arquivos = list(repo_dir.glob("GitHub_API-Runs-*.json"))
    if not arquivos:
        return None
    return max(arquivos, key=lambda arquivo: identificar_data(arquivo)[0])

def resumir(repo_dir: Path) -> dict | None:
    arquivo = ultima_captura(repo_dir)
    if arquivo is None:
        return None
    
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {"repositorio": repo_dir.name, "erro": "JSON inválido"}

    if isinstance(dados, dict) and "conclusion_counts" in dados:
        contagens = dados["conclusion_counts"]
        total = int(dados.get("total_count", sum(contagens.values())))
        sucesso = int(contagens.get("success", 0))
        falha = int(contagens.get("failure", 0))
        cancelado = int(contagens.get("cancelled", 0))
        ignorado = int(contagens.get("skipped", 0))
    else:
        runs = dados if isinstance(dados, list) else dados.get("workflow_runs", [])
        total = len(runs)
        sucesso = sum(1 for r in runs if r.get("conclusion") == "success")
        falha = sum(1 for r in runs if r.get("conclusion") == "failure")
        cancelado = sum(1 for r in runs if r.get("conclusion") == "cancelled")
        ignorado = sum(1 for r in runs if r.get("conclusion") == "skipped")

    execucoes_com_resultado = sucesso + falha
    _, coleta = identificar_data(arquivo)
    return {
        "repositorio": repo_dir.name,
        "coleta": coleta,
        "total_execucoes": total,
        "sucessos": sucesso,
        "falhas": falha,
        "cancelados": cancelado,
        "ignorados": ignorado,
        "taxa_sucesso_%": round((sucesso / execucoes_com_resultado * 100), 1)
        if execucoes_com_resultado > 0 else 0,
    }

def tabela() -> pd.DataFrame:
    linhas = [r for r in (resumir(d) for d in sorted(PASTA.iterdir()) if d.is_dir()) if r]
    return pd.DataFrame(linhas)

if __name__ == "__main__":
    print(tabela().to_string(index=False) or "Nenhuma captura de CI/CD encontrada.")
