# Dashboard R3

- D1 — Brenno: escopo, aceites, hipóteses, EVM, riscos, pessoas e decisões gerenciais (G1). Carlos: configuração, pipelines, releases, arquitetura, qualidade, PRs, uso de IA (G2) e Canvas Analytics (G3).
- D2 — Cadência em semanas de sete dias, de segunda a domingo. A R2 começa em 28/09.
- D3 — Corte em 30/11/2026 às 06h de Brasília.
- D4 — Cobertura de 85% em R1/R2 e 90% em R3.
- D5 — Como não houve apontamento exato de horas, usar estimativa retrospectiva aproximada: 7 h semanais na R1/R2 e 12 h na R3, com Leonardo somente na R1.

## Registro de decisão de implementação

**Causa:** a R3 requer novos painéis e preservação do histórico avaliado.
**Análise:** os leitores e baselines existentes fornecem parte dos insumos. Horas, aceites e resultados do MVP exigem comprovação independente.
**Decisão:** usar app_r3.py e módulos R3. Manter a matriz RN01–RN07 em formato compatível e acrescentar RN08/RN09.
**Resultado:** primeira versão local com painéis de escopo, EVM e riscos. A validação conjunta com Carlos permanece pendente.

## Fontes e pendências

- O sequenciador foi conferido com o FigJam; símbolos, cartões e vínculos estão registrados.
- Os aceites disponíveis foram relacionados às atas, capturas do Discord e confirmação da equipe sobre reuniões no Teams.
- As hipóteses usam uma amostra local sintética e identificada: quatro cálculos completos, dois parciais e dois indisponíveis. Nenhum resultado é apresentado como uso real.
- BACs conferidos no plano de custos v2.1 e registrados em metas.json: R1 R$ 23.611,37; R2 R$ 15.740,92; R3 R$ 19.676,14.

## Checklist de execução — docs/dashboard-r3

| Guia | Situação | Como e por quê |
| --- | --- | --- |
| B1 | Conferido | 12 cartões e legenda conferidos no FigJam. Issues de origem registradas com trilha de PRs e commits para os quatro cartões que estavam sem vínculo. |
| B2-B3 | Concluído com amostra controlada | As 13 US da R3 possuem aprovação para desenvolvimento; a US39 foi aprovada por Hugo no Discord em 16/11. As hipóteses apresentam quatro cálculos completos, dois parciais e duas indisponibilidades, sem confundir fixture com uso real. |
| B4 | Implementado e testado localmente | Exibe 13 planejadas, 13/13 aprovadas para desenvolvimento, 13/13 implementadas e aceite final em aberto, além da tabela das oito hipóteses. |
| C1 | Conferido | BACs da v2.1. EVM usa as janelas orçamentárias do plano; o contrato de Carlos fornece o corte. |
| C2 | Concluído com estimativa | horas.csv contém a reconstrução retrospectiva aproximada autorizada pela equipe: 7 h semanais na R1/R2 e 12 h na R3. |
| C3 | Implementado e testado | PV, EV, SPI e SV calculados para as três releases. AC, CPI e CV são apresentados como aproximados. A conferência final de Carlos permanece pendente. |
| F1 | Concluído e testado localmente | RN01-RN09 possuem situação, ocorrência, resposta, efeito e evidência; riscos sem confirmação não foram marcados como ocorridos. |
| F2-F3 | Concluído e testado localmente | Squads, capacidade por release e cadência semanal estão consolidadas. Horas realizadas são identificadas como estimativa retrospectiva aproximada. |
| G1 | Concluído e testado localmente | Cinco decisões verificadas com causa, análise, decisão, resultado e evidência. As três propostas da R2 foram revisadas e não contabilizadas sem comprovação completa. |
| A2-A4 | ChatbotOSCE integrado; pipelines verificadas novamente; conferência final de Carlos pendente | O repositório criado na R3 foi adicionado às leituras de PRs e pipelines e ao inventário de componentes/releases. A seleção das capturas de Actions passou a usar a data presente no nome do arquivo, corrigindo o uso indevido da primeira coleta de setembro. A coleta de 28/11 registra todos os repositórios e separa sucessos, falhas, cancelamentos e execuções ignoradas. |
| G2–G3 | Responsabilidade de Carlos | Retrospectiva de IA e Canvas Analytics permanecem fora do escopo de Brenno. |

Antes de qualquer push, testar o app combinado e verificar o diff. Cada commit deve incluir o trailer Co-authored-by com a identidade Git confirmada de Carlos.

### B1 — Conferência visual

- [x] Transcrever 12 cartões das etapas 1–4 e conferir que o marco MVP vem após a etapa 4.
- [x] Preservar E, $ e corações como marcações literais. A coluna valor mantém os dois grupos de símbolos.
- [x] Vincular os quatro cartões que estavam sem issue. O cartão de missões aponta para as issues do recorte diário e para a especificação do recorte semanal da US18.

### Atualização B1/B2

- [x] Legenda do FigJam confirmada: E = esforço, $ = negócio, ♥ = UX, com três níveis em cada dimensão.
- [x] Evidências do Discord registradas em docs/dashboard-r3.md. As referências detalham aprovações de cartões e recortes de US.
- [x] Completar os quatro vínculos principais que faltavam no Sequenciador. As aprovações pelo Teams sem ata identificada ficam registradas como confirmação da equipe.

- [x] B2 — Conferir as atas de 16/10, 19/10 e 26/10 e registrar decisões e aceites por recorte. As atas complementam os registros do Discord.

- [x] B2 — Registrar a confirmação de Brenno para as demais US, incluindo US42.
- [x] B2 — Registrar a decisão da US11: retirar a ajuda por IA do escopo atual e manter Saiba mais.

### B1 — Rastreabilidade dos quatro cartões

Busca por tema nas issues abertas e fechadas, PRs e commits de Doc, Web, BFF, Quiz-Service, Usuario-Service e ChatbotOSCE de 2026.2, com consulta ao histórico de 2026.1 para funcionalidades herdadas.

| Cartão | Issue de origem | Evidências de implementação |
| --- | --- | --- |
| Ganhar pontos de experiência (US04) | [Doc 2026.2 #63](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/63) | Rodadas, concessão de XP e progressão de nível. [Quiz-Service PR #10](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/10) · [BFF PR #4](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/pull/4) · [Web PR #12](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/12) · [Commit d765703](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/commit/d765703740ef77f3b993366f256a121357ab07c3) |
| Receber moedas por atividades concluídas | [Usuario-Service 2026.1 #77](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Usuario-Service/issues/77) | A história cobre recompensa de ATP por **acerto de questão**, com valor por dificuldade. [Quiz-Service PR #9 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Quiz-Service/pull/9) · [Web PR #61 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Web/pull/61) · [Commit herdado ac02f67](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/commit/ac02f6798cab459b19e167ab48d825867fdcb48b) |
| Ranking de pontos (US05) | [Usuario-Service 2026.1 #56](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Usuario-Service/issues/56) | A issue de origem segue aberta. O PR da interface a referencia. Na evolução por XP, a ordenação por XP vale para o ranking geral e entre amigos. [Web PR #75 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Web/pull/75) · [Commit herdado 302ab09](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/commit/302ab099d15411649ef743023000db288ee78965) · [BFF PR #4 de 2026.2](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/pull/4) |
| Criar lista de quiz para os alunos (US09) | [Usuario-Service 2026.1 #93](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Usuario-Service/issues/93) | A história descreve montagem e publicação de listas pelo professor. As issues #48 e #109 detalham as tarefas de tela e back-end. [Web issue #48 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Web/issues/48) · [Usuario-Service issue #109 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Usuario-Service/issues/109) · [Web PR #62 de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Web/pull/62) · [Commit herdado 17ecebd](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/commit/17ecebd867de9f7409ae51a97b3cd8f3ec791b31) |

O CSV aponta para a issue que descreve a história. PRs e commits documentam a implementação. A avaliação de aceite dos POs usa suas próprias evidências.

- [x] B2 — Confirmar o recorte diário e semanal das missões e registrar o aceite documental do cartão.

- [x] B2/B4 — Exibir o escopo aprovado na Lean Inception, o status das US e as referências individuais. Registrar que as gravações do Teams expiraram.
- [x] B3 — Confirmar jobs de homologação na janela da R2 e rastrear a inclusão da US04 pelos commits publicados.
- [x] B3 — Registrar a revisão dos testes e o motivo de indisponibilidade por hipótese conforme o guia.

### Conferência do Bloco B com o guia

- [x] B1 — Sequenciador, legenda, marco do MVP e vínculos conferidos.
- [x] B2 — Conferir atas e comentários. Registrar aprovação coletiva, referências individuais e ausência de data/PO quando não identificados.
- [x] B2 — Decisão da US11 registrada no painel e na documentação.
- [x] B3 — Conferir os schemas indicados e documentar as oito métricas e propostas de limiar antes da coleta para este painel.
- [x] B3 - Executar a amostra local controlada: quatro métricas completas, duas parciais e duas indisponíveis. A validação de negócio continua dependente de dados reais.
- [x] B4 — Exibir contagem e percentual do escopo aprovado, registros individuais e status das hipóteses.
- [x] B4 — Teste local passou com os dados atuais e com casos de validação, não validação, limiar posterior e evidência incompleta. Os casos de teste não foram gravados no CSV.
- [x] B3/A4 — Vincular o deploy da Web de 27/11 (c1ba8d5) e conferir o SHA servido e as rotas verificadas pelo Actions.


- [x] B1/B4 — Padronizar links de issues no Sequenciador com repositório, semestre e número. Cada link abre a issue correspondente.
- [x] B2/B4 — Registrar as 18 aprovações do Hugo por issue. Retirar o destaque isolado da US42, que consta no lote aprovado de acompanhamento.
