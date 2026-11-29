"""Adaptador do AgileEVM da R3 para o calculo preservado do dashboard R2."""

from __future__ import annotations

import ast
from datetime import date, datetime, time
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _calcular_evm_original():
    """Carrega somente ``calcular_evm`` de app.py, sem executar o app R2.

    O app R2 possui codigo Streamlit no nivel do modulo. Uma importacao comum
    renderizaria o dashboard antigo dentro da pagina R3. A extracao da funcao
    preserva exatamente o calculo avaliado sem alterar ou executar o restante.
    """
    caminho = Path(__file__).resolve().parents[1] / "app.py"
    arvore = ast.parse(caminho.read_text(encoding="utf-8"), filename=str(caminho))
    funcao = next(
        (no for no in arvore.body if isinstance(no, ast.FunctionDef) and no.name == "calcular_evm"),
        None,
    )
    if funcao is None:
        raise RuntimeError("A funcao calcular_evm nao foi encontrada em dashboard/app.py")
    modulo = ast.fix_missing_locations(ast.Module(body=[funcao], type_ignores=[]))
    namespace = {"date": date, "datetime": datetime}
    exec(compile(modulo, str(caminho), "exec"), namespace)
    return namespace["calcular_evm"]


def calcular(release: dict, corte: date, concluidos: int, total: int, horas=None, custo_hora=25.19):
    """Calcula EVM e acrescenta custo quando existem horas informadas.

    Na R3, as horas foram reconstruídas retrospectivamente e são aproximadas;
    a interface identifica AC, CPI e CV como indicadores aproximados.
    """
    if total <= 0:
        return {chave: None for chave in ("BAC", "PPC", "APC", "PV", "EV", "AC", "SPI", "CPI", "SV", "CV")}

    release_original = {
        "inicio": date.fromisoformat(release["inicio"]),
        "fim": date.fromisoformat(release["fim"]),
        "orcamento": float(release["orcamento"]),
    }
    base = _calcular_evm_original()(
        release_original,
        {},
        concluidos,
        total,
        datetime.combine(corte, time.max),
    )

    horas_validas = [float(valor) for valor in (horas or [])]
    ac = sum(horas_validas) * float(custo_hora) if horas_validas else None
    ev = base["ev"]
    pv = base["pv"]
    return {
        "BAC": release_original["orcamento"],
        "PPC": base["ppc"],
        "APC": base["apc"],
        "PV": pv,
        "EV": ev,
        "AC": ac,
        "SPI": base["spi"],
        "CPI": ev / ac if ac else None,
        "SV": ev - pv,
        "CV": ev - ac if ac else None,
    }
