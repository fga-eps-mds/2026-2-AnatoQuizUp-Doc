# Validação do EVM da R3

Data da validação local: 29/11/2026.

## Fontes e regras

- BACs e períodos: `docs/produto/plano-de-custos.md`, versão 2.1.
- Fórmula preservada: `calcular_evm` de `dashboard/app.py`.
- Escopo: quantidade de US implementadas dividida pela quantidade planejada, com peso igual por falta de story points.
- R1: registro histórico de 6 de 11 itens, conforme `docs/dashboards.md`.
- R2: fechamento das issues como evidência histórica no recorte disponível.
- R3: 13 US funcionais implementadas no ZenHub, distribuídas em EP05, EP06 e EP07.
- R1 e R2 usam horas retrospectivas estimadas; R3 usa 376,5 horas informadas na planilha.
- O AC da R3 preserva a precisão interna da planilha; R$ 25,19 é apenas a taxa arredondada para exibição.

## Conferência por release

Fórmulas:

- PPC = dias decorridos / dias da release, limitado a 100%.
- APC = itens ou US implementadas / total do recorte.
- PV = PPC × BAC.
- EV = APC × BAC.
- SPI = EV / PV.
- AC = horas consideradas × custo-hora.
- CPI = EV / AC.

| Release | Corte | Implementadas / planejadas | BAC | PV | EV | AC aprox. | SPI | CPI aprox. | SV | CV aprox. |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R1 | 27/09/2026 | 6/11 itens | R$ 23.611,37 | R$ 23.611,37 | R$ 12.878,93 | R$ 11.637,78 | 0,55 | 1,11 | -R$ 10.732,44 | R$ 1.241,15 |
| R2 | 25/10/2026 | 3/5 US | R$ 15.740,92 | R$ 15.740,92 | R$ 9.444,55 | R$ 7.053,20 | 0,60 | 1,34 | -R$ 6.296,37 | R$ 2.391,35 |
| R3 | 28/11/2026 | 13/13 US | R$ 19.676,14 | R$ 19.113,96 | R$ 19.676,14 | R$ 9.483,69 | 1,03 | 2,07 | R$ 562,18 | R$ 10.192,45 |

## Conferência acumulada da planilha AgileEVM

A linha S15 é preservada separadamente no painel para a verificação manual exigida pelo guia. Ela representa o acumulado do projeto até a R3 e não é misturada à comparação isolada entre releases.

| Sprint | PV acumulado | EV acumulado | AC acumulado | SPI | CPI | SV acumulado | CV acumulado |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S15 | R$ 59.028,43 | R$ 57.341,91 | R$ 9.483,69 | 0,97 | 6,05 | -R$ 1.686,53 | R$ 47.858,22 |

## Resultado da verificação

- [x] A comparação principal usa valores isolados e comparáveis por release.
- [x] A conferência acumulada reproduz a linha S15 da planilha AgileEVM.
- [x] R1 e R2 usam estimativas retrospectivas explicitamente identificadas.
- [x] R3 usa as horas informadas na planilha, sem substituí-las pela capacidade prevista de 600 horas.
- [x] Canvas Analytics e painel EVM usam os mesmos totais.
- [x] A baseline funcional da R3 considera somente EP05, EP06 e EP07.

## Decisão C-D1 — tratamento das horas

**Causa:** R1 e R2 não possuem apontamentos completos, enquanto a R3 possui horas informadas por integrante e semana.

**Decisão:** estimar retrospectivamente R1 e R2 com 7 horas semanais por integrante; usar as 376,5 horas registradas para a R3. A capacidade prevista da R3, de 600 horas, não é tratada como capacidade realizada.

**Resultado:** AC, CPI e CV permanecem aproximados, mas a origem de cada release fica explícita e os valores de capacidade, EVM e Canvas permanecem coerentes.
