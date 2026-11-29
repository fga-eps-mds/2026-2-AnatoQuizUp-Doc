# Validação do Bloco F — Riscos, pessoas e cadência

Data da validação: 28/11/2026.

## Resultado

- F1 — riscos: concluído.
- F2 — pessoas e capacidade: concluído com valores realizados aproximados.
- F3 — painel integrado: concluído.

## Fontes utilizadas

| Informação | Fonte |
| --- | --- |
| Identificação, probabilidade e impacto dos riscos RN01–RN09 | `docs/produto/plano-de-riscos.md` |
| Concentração dos fechamentos da R2 | `docs/dashboard-r2.md` |
| Reavaliação de custos e riscos | Issue de documentação nº 78 |
| Equipe inicial | `docs/metodologia/quadro-conhecimento.md` |
| Equipe após a R1 | Confirmação de Brenno em 28/11/2026 |
| Squads da R3 | Confirmação de Brenno e responsáveis dos épicos EP05, EP06 e EP07 |
| Cadência | Exportação das issues do GitHub e histórico do dashboard R2 |

## Decisões

### F-D1 — Ocorrência dos riscos

Um risco somente é marcado como “Ocorreu” quando existe evidência documental ou confirmação da equipe. Ausência de evidência não é transformada em ocorrência. Por isso o painel diferencia “Não ocorreu” de “Sem evidência de ocorrência”.

### F-D2 — Capacidade e horas realizadas

Não houve apontamento exato de horas por integrante. Por decisão da equipe, foram adotadas estimativas retrospectivas aproximadas:

| Release | Integrantes | Média semanal por integrante | Semanas | Capacidade aproximada |
| --- | ---: | ---: | ---: | ---: |
| R1 | 11 | 7 h | 6 | 462 h |
| R2 | 10 | 7 h | 4 | 280 h |
| R3 | 10 | 12 h | 5 | 600 h |

Leonardo participou somente da R1. Os valores alimentam AC, CPI e CV, mas esses indicadores devem ser lidos como aproximados, não como custos reais medidos.

### F-D3 — Cadência

A cadência representa o fluxo semanal do backlog e não mede diretamente implementação nem aceite. No corte de 28/11, as 13 US funcionais estavam implementadas e o aceite final permanecia em aberto.

## Verificações esperadas

- 9 riscos RN01–RN09 no painel.
- 11 integrantes na R1 e 10 integrantes na R2/R3.
- Leonardo ausente da R2 e da R3.
- Capacidades totais de 462 h, 280 h e 600 h.
- Aviso visível informando que as horas realizadas são aproximadas.
- Cadência apresentada separadamente do indicador de US implementadas.

## Validação local executada

- [x] Arquivos JSON válidos.
- [x] Arquivos CSV lidos e totais conferidos.
- [x] Sintaxe dos módulos Python validada.
- [x] Bloco F executado com Streamlit AppTest sem exceções.
- [x] Aplicação R3 completa executada com Streamlit AppTest sem exceções.
- [x] EVM executado com AC, CPI e CV preenchidos para R1, R2 e R3.
- [x] Cadência da R3 conferida no recorte funcional e apresentada separadamente das 13 US implementadas.
