"""Registra um resumo de cobertura Jest. Uso: python3 registrar.py REPO NIVEL CAMINHO_RELATIVO "PROCEDIMENTO"."""
import json, subprocess, sys
from datetime import datetime
from pathlib import Path

repo, nivel, rel, procedimento = sys.argv[1:5]
dir_repo = Path.home() / "EPS" / f"2026-2-AnatoQuizUp-{repo}"
origem = dir_repo / rel
bruto = json.loads(origem.read_text(encoding="utf-8"))
assert "total" in bruto, "resumo sem bloco total"
commit = subprocess.check_output(["git", "-C", str(dir_repo), "rev-parse", "--short", "HEAD"], text=True).strip()
branch = subprocess.check_output(["git", "-C", str(dir_repo), "branch", "--show-current"], text=True).strip()
gerado = datetime.fromtimestamp(origem.stat().st_mtime).astimezone().isoformat(timespec="seconds")
registro = {"repositorio": repo, "nivel": nivel, "branch": branch, "commit": commit,
            "gerado_em": gerado, "procedimento": procedimento, "total": bruto["total"]}
destino = Path(__file__).resolve().parent / repo / nivel
destino.mkdir(parents=True, exist_ok=True)
arq = destino / f"jest-coverage-{repo}-{nivel}-{datetime.fromisoformat(gerado).strftime('%m-%d-%Y')}.json"
arq.write_text(json.dumps(registro, ensure_ascii=False, indent=2), encoding="utf-8")
print(arq.relative_to(Path.cwd()), commit, {k: registro["total"][k]["pct"] for k in ["lines","statements","functions","branches"]})
