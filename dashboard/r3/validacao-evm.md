# Validacao do EVM da R3

Data da validacao local: 28/11/2026.

## Fontes e regras

- BACs e periodos: `docs/produto/plano-de-custos.md`, versao 2.1.
- Formula preservada: `calcular_evm` de `dashboard/app.py`.
- Escopo: quantidade de US implementadas dividida pela quantidade de US planejadas, com peso igual por falta de story points.
- R1: o registro historico disponivel usa 6 de 11 itens, conforme `docs/dashboards.md`.
- R2: o fechamento das issues permanece como evidencia historica de implementacao no recorte disponivel.
- R3: 13 US funcionais confirmadas no ZenHub, distribuidas em EP05 (4), EP06 (4) e EP07 (5). Os dois agrupamentos de documentacao nao entram no baseline funcional.
- AC, CPI e CV usam horas reconstruidas retrospectivamente e devem ser interpretados como aproximados.
- R1 usa 11 integrantes; R2 e R3 usam 10. Leonardo participou somente da R1.

## Conferencia independente

Formulas recalculadas:

- PPC = dias decorridos / dias da release, limitado a 100%.
- APC = US fechadas / US do recorte.
- PV = PPC x BAC.
- EV = APC x BAC.
- SPI = EV / PV.
- SV = EV - PV.

| Release | Corte | US implementadas / planejadas | BAC | PV | EV | AC aprox. | SPI | CPI aprox. | SV | CV aprox. |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R1 | 27/09/2026 | 6/11* | R$ 23.611,37 | R$ 23.611,37 | R$ 12.878,93 | R$ 11.637,78 | 0,55 | 1,11 | -R$ 10.732,44 | R$ 1.241,15 |
| R2 | 25/10/2026 | 3/5 | R$ 15.740,92 | R$ 15.740,92 | R$ 9.444,55 | R$ 7.053,20 | 0,60 | 1,34 | -R$ 6.296,37 | R$ 2.391,35 |
| R3 | 28/11/2026 | 13/13 | R$ 19.676,14 | R$ 19.113,96 | R$ 19.676,14 | R$ 15.114,00 | 1,03 | 1,30 | R$ 562,18 | R$ 4.562,14 |

\* Na R1, a fonte historica chama a unidade de itens. A interface preserva a coluna solicitada com a legenda de que R1 nao possui baseline historica em US.

## Resultado da verificacao

- [x] Os valores calculados pelo modulo R3 coincidem com o recalculo independente acima.
- [x] O BAC da R3 deixou de ser nulo e passou a vir de `metas.json`.
- [x] AC, CPI e CV são calculados a partir da estimativa retrospectiva e identificados como aproximados.
- [x] O calculo R3 reutiliza a funcao `calcular_evm` preservada de `dashboard/app.py` sem executar a interface da R2.
- [x] A baseline funcional da R3 considera somente EP05, EP06 e EP07: 13 US implementadas.
- [ ] Carlos deve conferir uma release e registrar o aceite desta validacao antes do encerramento do bloco.

## Decisao C-D1 - tratamento das horas aproximadas

**Causa:** nao existem horas reais preenchidas por integrante e semana, mas a equipe forneceu uma aproximacao de carga semanal.

**Analise:** sem a estimativa, AC, CPI e CV ficariam indisponiveis. A equipe autorizou o uso aproximado desde que a natureza nao exata estivesse visivel.

**Decisao:** preencher `horas.csv` com a reconstrucao aproximada de 7 h semanais por integrante na R1/R2 e 12 h na R3. Leonardo participou somente da R1; portanto, a R1 tem 11 integrantes e a R2/R3 têm 10.

**Resultado:** AC, CPI e CV passaram a ser calculados, mas a interface e a documentação os classificam explicitamente como aproximados, não como medições exatas.

## Decisao C-D2 - baseline funcional e estado das US da R3

**Causa:** no corte de 28/11, as 13 US estavam implementadas, enquanto o aceite final dos POs ainda não havia sido realizado.

**Analise:** o EVM deve medir o trabalho implementado sem confundir implementação com a validação final do produto. O ZenHub organiza a R3 em cinco agrupamentos, mas dois deles são tarefas de documentação e não fazem parte do escopo funcional.

**Decisao:** usar como baseline funcional somente EP05, EP06 e EP07, totalizando 13 US. O EVM usa 13/13 implementadas; o aceite dos POs permanece no painel de escopo.

**Resultado:** o EVM representa o desenvolvimento concluido sem misturar tarefas de documentacao ou o atraso administrativo no fechamento das issues.
