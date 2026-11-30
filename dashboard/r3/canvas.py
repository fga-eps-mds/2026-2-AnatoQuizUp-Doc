from dashboard.r3.escopo.painel import contar_us_r3
from dashboard.r3.qualidade.painel import cobertura_quiz


def linha_r3_escopo(aceites):
    total, aprovadas, implementadas = contar_us_r3(aceites)
    return {
        "Release": "R3",
        "US planejadas": total,
        "US aprovadas": aprovadas,
        "US implementadas": implementadas,
    }


def linha_custo_evm(registro):
    return {
        "PV (R$)": registro["PV"],
        "EV (R$)": registro["EV"],
        "AC (R$)": registro["AC"],
        "SPI": round(float(registro["SPI"]), 2) if registro["SPI"] is not None else "-",
        "CPI": round(float(registro["CPI"]), 2) if registro["CPI"] is not None else "-",
        "BAC (R$)": registro["BAC"],
    }


def linha_qualidade():
    cobertura = cobertura_quiz()
    if cobertura is None:
        return {"Cobertura Quiz-Service": "indisponível: sem registro em coletas-r3/"}
    linha_linhas = next(t for t in cobertura["tipos"] if t["tipo"] == "Linhas")
    return {
        "Cobertura Quiz-Service (linhas, %)": linha_linhas["percentual"],
        "Commit": cobertura["commit"],
        "Data da execução": "28/11/2026, 14h17",
    }
