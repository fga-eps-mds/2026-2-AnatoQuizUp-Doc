# Dashboard Analítico da R3 — AnatoQuizUp

Equipe: Carlos e Brenno.
Entrega: segunda, 30/11/2026, até 06h (horário de Brasília), no Aprender 3.
Base: app Streamlit do R2 (`dashboard/app.py`), que não é alterado. Os artefatos novos ficam em `dashboard/r3/`, `dashboard/app_r3.py`, `dashboard/config/` e `coletas-r3/`.

## Decisões D1 a D6 (guia, seção 3)

| # | Decisão | Fonte | Responsável | Data |
|---|---|---|---|---|
| D1 | Divisão de blocos: A (configuração e CI/CD), B (escopo, aceites e hipóteses), C (custo e EVM), D (arquitetura), E (qualidade e PRs), F (riscos e pessoas), G (decisões, IA e Canvas) | Guia, seção 4 | Carlos e Brenno | 27/11/2026 |
| D2 | Velocity com sprints de 7 dias, de segunda a domingo, a partir de 28/09. Mesmo critério do R2 (`calcular_velocity` em `app.py`). A velocity do R3 não é comparável à do R2, porque usa captura mais recente | Guia, seção 3, `app.py` | Carlos e Brenno | 27/11/2026 |
| D3 | Data de corte: 30/11/2026, 06h (horário de Brasília) | Aprender 3, cronograma, semana 17 | Carlos e Brenno | 27/11/2026 |
| D4 | Metas de cobertura: 85% para R1 e R2, 90% para R3 | Critérios de avaliação do cronograma | Carlos e Brenno | 27/11/2026 |
| D5 | Horas reais: registro e consolidação do esforço individual para apuração do Custo Real (AC) | Planilha plano-de-custos-anatoquizup.xlsx, aba Horas, comunicado ao grupo em 28/11/2026 | Cada integrante, a própria linha | até 29/11/2026, 12h |
| D6 | Orçamento de referência da R3 = BAC baseline (13 pessoas): R$ 19.676,14. Equipe efetiva para o AC: 10 integrantes, conforme célula "Equipe efetiva atual" da aba Parâmetros da planilha salva em c56b4f0 | docs/assets/plano-de-custos-anatoquizup.xlsx, abas Orçamento e Parâmetros | Carlos e Brenno | 28/11/2026 |

## Decisões de implementação já tomadas

- **Regra de reexecução (CI/CD):** cada ID de run conta uma vez; `run_attempt > 1` não adiciona execução e aparece em coluna própria.
- **Taxa de sucesso:** sucessos ÷ (sucessos + quebras), na primeira tentativa disponível. O export não contém o resultado inicial dos runs reexecutados; essa lacuna aparece em coluna própria e não é inferida.
- **Taxa de merge de PR:** mergeados ÷ (mergeados + fechados sem merge). Abertos ficam fora.
- **Defeito de produto (proxy por PR):** correção de comportamento em `src/` de runtime, sem mocks nem testes. Classificação revisada em `dashboard/config/defeitos_revisados.csv`.
- **E1 por issues:** a consulta paginada à API GitHub em 28/11, filtrando PRs, não encontrou issues reais nos quatro repositórios de código. Sem issues com rótulos/releases e sem captura arquivada, o painel informa a métrica exigida como indisponível; o proxy por PR fica separado.
- **Release implantada:** só conta com SHA comprovado. Documentação sem SHA é categoria separada. A R3 é planejada, sem tag.
- **Cobertura unitária:** Quiz-Service com registro em `coletas-r3/` (commit feb9996). Demais repositórios e níveis aparecem como lacuna.
- **Resultado de sistema:** 9 aprovados, 2 falhas, 2 bloqueados, de 21 a 23/10/2026. Não é cobertura.
- **Hierarquia Q-Rapids:** provisória. Mapeamento do time, baseado na ISO/IEC 25010. Aguarda validação do professor.
- **Armazenamento:** saídas do R3 ficam em `coletas-r3/`. `analytics-raw-data/` é só para capturas brutas automáticas, lidas pelo R2 e pelo R3.
- **Origem do EVM:** `horas.csv` mantém as horas estimadas por integrante e semana usadas pelo painel. A matriz acumulada por release/sprint está em `evm-agil.csv`, exportada da aba AgileEVM da planilha `docs/assets/plano-de-custos-anatoquizup.xlsx` (valores calculados) em 28/11/2026; a planilha é a fonte única e a matriz não é editada à mão.
- **Janela de atuação da R3:** S12 a S15 (02/11 a 29/11/2026), conforme a planilha. Antes de S12 não há horas nem pontos registrados. S11 aparece zerado e fica fora do cálculo da R3.
- **Ressalva do CPI (EVM):** o CPI de S15 é 5,57. O valor é efeito de metodologia: o EV usa o PV calculado com a baseline de 13 pessoas, e o AC usa a equipe efetiva de 10 pessoas. Com menos pessoas no custo real, o CPI sobe. Não é medida de produtividade e não deve ser lido como eficiência do time.

## Pendências registradas

- Validação da hierarquia Q-Rapids pelo professor.
- Capturas de issues com rótulos `bug`/`enhancement` e release atribuída nos quatro repositórios de código (E1).
- Confirmação de que `mockAuthService` rodava em produção (PR 29 do Web).
- Confirmação de que a mudança do fundo do avatar é correção, não funcionalidade nova (PR 53 do Web).
- Captura de cobertura para BFF, Usuario-Service e Web na janela da R3.

## Contratos

Os formatos de dados ficam em `dashboard/r3/CONTRATOS.md`. Este README registra as decisões, o contrato registra os formatos.

## Verificações

- V1 (EVM × planilha): confere (SPI 0,97; AC R$ 9.483,69; CPI 6,05).
- V2 (runs × API): confere, com diferença explicada no Web (440 na captura, 441 na API).
- V3 (PRs × leitor): confere.
- V4 (índice composto): indisponível por falta de pesos aprovados.
- V5 (aceites): pendente do grupo.

Detalhes em `CONTRATOS.md`, seção "Verificações de cálculo".