# Dashboard Analítico R3

## Decisões gerenciais

As cinco decisões verificadas também alimentam a página **Decisões** do Streamlit por meio de `dashboard/config/decisoes.csv`.

| ID | Causa observada | Análise | Decisão adotada | Resultado | Evidência |
| --- | --- | --- | --- | --- | --- |
| G1-D01 | Leonardo participou somente da R1, reduzindo a equipe de 11 para 10 integrantes. | Manter a capacidade anterior superestimaria o esforço disponível. A composição das squads foi confirmada separadamente. | Atualizar a baseline para 10 integrantes na R2 e na R3. | Capacidade aproximada corrigida para 280 h na R2 e 600 h na R3; as 13 US da R3 foram implementadas. | `dashboard/r3/validacao-riscos-pessoas.md` |
| G1-D02 | O ZenHub apresentava cinco agrupamentos na R3. | Dois agrupamentos continham somente documentação e aumentariam artificialmente o escopo funcional. | Usar somente EP05, EP06 e EP07, totalizando 13 US planejadas. | O painel passou a comparar 13 implementadas com 13 planejadas, sem tarefas documentais. | `dashboard/r3/validacao-evm.md` |
| G1-D03 | As 13 US estavam implementadas, enquanto a validação final dos POs ainda não havia sido realizada. | Implementação e aceite final representam eventos diferentes. | Medir implementação e aceite final separadamente. | O painel mostra 13/13 implementadas e aceite final em aberto. | `dashboard/r3/validacao-riscos-pessoas.md` |
| G1-D04 | Não houve apontamento semanal exato de horas. | Sem esforço informado, AC, CPI e CV ficariam indisponíveis; uma aproximação não poderia ser apresentada como medição exata. | Usar estimativa retrospectiva explicitamente aproximada: 7 h semanais na R1/R2 e 12 h na R3. | Capacidade e indicadores de custo foram calculados com aviso explícito de aproximação. | `dashboard/r3/validacao-evm.md` |
| G1-D05 | A ajuda por IA prevista na US11 não permaneceu no escopo atual. | O banco já possuía o campo Saiba mais, enquanto contabilizar o chatbot representaria uma entrega não mantida nessa história. | Retirar a ajuda por IA da US11 e manter somente Saiba mais. | O escopo documentado passou a refletir o produto efetivamente mantido. | `docs/backlog/visao-geral.md` |

As três propostas da [R2](dashboard-r2.md) foram revisadas separadamente em `dashboard/config/revisao-decisoes-r2.csv`. Nenhuma foi contabilizada automaticamente: as duas primeiras tiveram adoção apenas parcial e a proposta de segurança depende das evidências finais do bloco de qualidade conduzido por Carlos.

## Uso de IA

| Data | Ferramenta | Prompt real | Saída e verificação |
| --- | --- | --- | --- |
| 27/11/2026 | Codex | “Vamos fazer o dashboard para a Release 3 seguindo este guia. Tudo que for atribuído a ‘Brenno’ é minha parte. Vamos ao trabalho.” | A IA gerou a primeira versão dos painéis e leu o sequenciador documentado na EAP. O teste da primeira versão detectou erro com o CSV de horas vazio. A seleção foi ajustada e submetida a novo teste. A transcrição do FigJam, os aceites, os limiares e os próprios registros de IA aguardam revisão humana. |

## Solicitação de dados — rascunho para o Discord

Pessoal, para o Dashboard R3, preciso das horas efetivamente trabalhadas de cada integrante por semana, identificando a segunda-feira de referência. POs, preciso também das histórias aceitas, com data e link da confirmação ou ata. Vamos confirmar o prazo de retorno no planejamento do bloco.

## Evidências de aceite do Bloco B

Fonte: capturas fornecidas do [canal de validação no Discord](https://discord.com/channels/1534181734655070248/1534181735703777372). Os horários são os exibidos nas capturas. O link aponta para o canal, pois os IDs das mensagens não foram fornecidos. Os aceites abaixo se referem às histórias e propostas apresentadas ao PO.

### XP

Em 19/10/2026, às 01:23, Hugo de Verson respondeu “Validado!” à solicitação de Henrique de 13/10 sobre receber XP e evoluir de nível ao concluir quizzes (US04).

### OSCE

Em 16/11/2026, às 00:24, Hugo respondeu “Aprovado” à mensagem de Gabriel de 11/11 que lista as issues #195, #196, #197 e #198 dos casos OSCE.

### Itens de avatar

Em 16/11/2026, às 00:25, Hugo respondeu “Aprovado!” à mensagem de Arthur de 11/11 com #199, #202 e #203. A #199 corresponde à compra de novos itens de avatar.

A US39 ([#281](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/281)) foi aprovada por Hugo no Discord em 16/11/2026, conforme confirmação de Brenno. A evidência aponta para o canal de validação do projeto.

### Aprovações de recortes e registros complementares

- 27/09, 13:52: Hugo aprovou a história #27 de avatar padrão, enviada por Leticia em 23/09. O cartão também inclui personalização (#26).
- 19/10, 01:22: Hugo validou as missões diárias (#84), em resposta a Matuda. O aceite do formato semanal está registrado na ata de 16/10.
- 16/11, 00:27: Hugo aprovou as histórias #205–#209 de acompanhamento de alunos e listas. O lote é evidência de aceite dessas histórias específicas. A cobertura integral dos cartões de relatório e resultados ainda precisa ser conferida.
- 08/10 e 30/10: há confirmação de que os formulários da R1 e da R2 foram respondidos. As capturas não mostram as respostas por história.
- Brenno informou que as demais US foram aprovadas em reuniões pelo Teams. As gravações dessas reuniões expiraram. A confirmação da equipe registra a origem desses aceites.


### Evidências complementares de reuniões com os POs

| Reunião | O que a ata confirma | Aplicação no indicador |
| --- | --- | --- |
| [16/10 — XP, elos e missões](reunioes/reuniao-16-10-26.md) | Aprovação dos formatos diário e semanal. Proposta de quiz e XP condicionada à revisão das US e critérios de progressão ainda em revisão. | Complementa a evidência de missões diárias. A ata cobre os dois formatos do cartão, diário e semanal. O XP conserva o aceite posterior de 19/10 no Discord. |
| [19/10 — Gamificação](reunioes/reuniao-19-10-26.md) | Sinalização de elo em risco aos 7 dias e início da perda aos 9. Aprovação conceitual das ofensivas, validação anterior das missões diárias e demanda de visibilidade do avatar. | Registra a decisão sobre inatividade e confirma o recorte diário. A história de ofensivas ainda seria formalizada e enviada para validação. Visibilidade do avatar aparece como encaminhamento. |
| [26/10 — Simulador OSCE](reunioes/reuniao-26-10-26.md) | Alinhamento de escopo e arquitetura do simulador com os POs, incluindo casos estruturados e avaliação por rubricas. | Complementa o aceite explícito do lote #195–#198 no Discord em 16/11. O cartão OSCE entra uma vez no indicador. |

### Confirmação complementar da equipe

O escopo aprovado pelos POs no Teams foi confirmado por Brenno. Os aceites individuais identificados no Discord estão associados às respectivas issues no CSV. Brenno informou que a ajuda por IA da US11 saiu do escopo atual. A orientação é manter apenas o campo Saiba mais, que já existe no banco. A aprovação das histórias do simulador OSCE segue registrada no escopo correspondente.


### Missões diárias e semanais

O recorte do cartão foi confirmado por Brenno em 27/11/2026. A [ata de 16/10](reunioes/reuniao-16-10-26.md) registra a aprovação dos formatos diário e semanal com Hugo. Em 19/10, Hugo validou a US das missões diárias (#84) no Discord, data registrada no CSV para a issue de missões diárias. A [especificação das missões semanais](produto/missoes-semanais.md) registra a confirmação da equipe em 26/10 sobre a aprovação do escopo, das metas e das recompensas pelos POs.


## Evidências de homologação para o Bloco B3

Segundo Brenno, a versão do sistema é disponibilizada em ambiente de homologação restrito. O processo informado é publicar em homologação as US aprovadas ao final de cada release. As notas da release documentam o escopo e a tag; a execução de CD e o commit publicado permitem verificar a versão por serviço.

Em 26/10/2026, no horário de Brasília, o GitHub Actions registrou os seguintes jobs bem-sucedidos. Os logs confirmam o checkout dos commits abaixo. Os jobs também registram publicação e a checagem da versão da Web ou da saúde do serviço. São exemplos de execuções na janela da R2.

| Componente | Execução de homologação | Commit publicado |
| --- | --- | --- |
| Web | [Actions 40438923712](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/actions/runs/40438923712) | [a7520cf](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/commit/a7520cfd067a86e85f257f4347fbf2ba1d2088c9) |
| BFF | [Actions 40438709575](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/actions/runs/40438709575) | [5cc7d75](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/commit/5cc7d750849427912c2d99c10429799229bb6834) |
| Quiz-Service | [Actions 40438835575](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/actions/runs/40438835575) | [4cd331c](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/commit/4cd331c95dcee0014fac1ded405155a51c3b436a) |
| Usuario-Service | [Actions 40438894100](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service/actions/runs/40438894100) | [fc4aad0](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service/commit/fc4aad0255a1c0f32751edf844c56957ff062c63) |

### Repositório ChatbotOSCE criado na R3

O [ChatbotOSCE](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-ChatbotOSCE) foi criado em 13/11/2026 para acomodar o microserviço de simulação dos casos clínicos OSCE. Na coleta de 28/11, a `main` possuía 22 commits e terminava no commit `4fd2977`. Os sete PRs encontrados estavam mergeados e possuíam revisão. O GitHub Actions registrava 23 execuções: 18 sucessos e 5 falhas, taxa de sucesso de 78,3%.

A [execução de exportação de métricas](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-ChatbotOSCE/actions/runs/45740154920) gerou um artefato para o commit `4fd2977`. A existência do artefato foi registrada, mas os valores internos não foram incorporados porque seu conteúdo não estava disponível na extração atual. O repositório não possuía GitHub Release ou tag publicada; por isso a versão do `package.json` não foi contabilizada como release. Também não foi encontrada evidência de publicação desse serviço em homologação nessa coleta.

**Exemplo de rastreabilidade da US04 (XP).** A comparação de ancestralidade confirmou que os commits de implementação da Web (d765703), do BFF (8244c15) e do Quiz-Service (647464f) estão contidos nos commits publicados acima. Isso comprova a inclusão técnica da US04 nessas publicações. Ainda falta conciliar a tag e os commits de cada release e obter resultados agregados ou relatórios de validação da versão com período e amostra para preencher as hipóteses.


### Aprovação do Sequenciador na Lean Inception

Conforme confirmação de Brenno em 27/11/2026, os 12 cartões presentes no Sequenciador da Lean Inception compõem o escopo aprovado pelos POs em reuniões pelo Teams. As gravações expiraram. As atas disponíveis e as capturas do Discord são referências complementares para cartões e histórias específicas. Esse registro se refere ao planejamento original. No escopo atual da US11, permanece o campo Saiba mais e a ajuda por IA foi retirada. A US42 integra o lote de acompanhamento docente aprovado por Hugo no Discord em 16/11, junto das US41, US43, US44 e US45.

## Bloco B3 — Protocolo de coleta das hipóteses

As oito métricas seguem a seção B3 do guia. Os critérios do CSV são propostas registradas em 27/11/2026, antes da coleta de uso para este painel. Confirmar os limiares com a equipe e os POs. Quando a definição efetiva ocorrer depois da primeira consulta aos dados, marcar “Limiar posterior à coleta” e explicar o motivo no resultado.

1. Pelo inventário A4, identificar a última versão homologada dos serviços relevantes e guardar tag/SHA, link do deploy confirmado e horário de Brasília. As execuções de outubro são evidências históricas. A linha da R3 datada de 30/11 no inventário preliminar precisa de registro de deploy para servir de evidência da versão.
2. Definir início, fim exclusivo e corte em horário de Brasília. Registrar a população e separar testes controlados de uso real. Em retorno, incluir apenas pessoas com a janela completa de observação.
3. Extrair os agregados na homologação com acesso autorizado de leitura. A documentação da R2 especifica uma consulta administrativa para conclusão, acerto e retorno. Conferir se está disponível na versão publicada antes de usá-la. Exportar apenas agregados, sem identificadores de estudantes.
4. Preencher fonte, versão, período, amostra e resultado no CSV. Usar “Validada — …” ou “Não validada — …” com o valor observado e a comparação. Sem dado verificável ou com denominador ausente, registrar “Indisponível — …” e o motivo.

| Métrica | Como obter o dado |
| --- | --- |
| Quizzes concluídos | Contar tentativas iniciadas na janela e quantas concluíram até o corte. Dividir concluídas por iniciadas. |
| Acerto após revisão | Parear respostas do mesmo estudante e da mesma questão antes e depois de uma revisão registrada. O schema contém horário e alternativa; a revisão exige evidência adicional. |
| Atividade e retorno semanal | Agrupar usuários distintos com quiz concluído em cada semana completa. Dividir quem aparece nas duas semanas pela coorte da primeira. |
| Retorno após primeira atividade | Contar quem concluiu outro quiz entre 24 horas e 7 dias após a primeira conclusão. Exigir sete dias completos de observação. Informar se o histórico cobre somente a primeira atividade observada. |
| Listas atribuídas e concluídas | Contar pares aluno–lista da população elegível na atribuição e as submissões até o prazo. Reportar listas sem prazo em separado. |
| Temas com maior incidência de erro | Agrupar respostas de listas submetidas por tema. Dividir erros por respostas e conferir os três primeiros com um professor. Registrar o volume por tema. |
| Conteúdos aprovados e rejeitados | Consultar decisões editoriais com data e responsável, ou executar roteiro controlado. O status ativo/inativo não registra essa decisão. |
| Uso da gamificação | Contar usuários distintos por evento de uso de cada recurso. Transações e missões cobrem parte da coleta. Conferir telemetria de ranking e histórico de alterações do avatar. |

Fontes: [schema do Quiz-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/blob/main/prisma/schema.prisma) · [schema do Usuario-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service/blob/main/prisma/schema.prisma) · [Métricas de produto da R2](metricas-produto-r2.md).

### Conferência complementar de aceites

As atas de 06/10 e 10/11 registram alinhamentos técnicos e de escopo. A segunda cita a validação anterior da abordagem gamificada de missões e registra que as novas histórias do painel docente e da loja ainda exigiam confirmação naquela data. Os aceites no Discord são posteriores. A busca nos comentários das issues identificou referência complementar para o avatar padrão na [#27](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/27#issuecomment-5798154612). A aprovação coletiva pelo Teams segue registrada conforme confirmação da equipe. Nos aceites confirmados sem data exata, a data fica em branco no CSV.

### Fonte agregada já implementada

O [commit do Quiz-Service publicado pelo Actions na janela da R2](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/blob/4cd331c95dcee0014fac1ded405155a51c3b436a/src/modules/quiz/quiz.routes.ts) contém a rota administrativa de métricas. Pelo BFF de homologação, consultar com uma conta autorizada:

    GET /api/v1/quiz/metricas-r2?inicio=<ISO-8601-com-offset>&fim=<ISO-8601-com-offset>

O retorno contém quizzes iniciados e concluídos, total de acertos e questões, e usuários elegíveis e retornados em sete dias. Guardar a resposta agregada, a versão, a janela e o instante da coleta. A taxa de conclusão usa o estado no instante da consulta para as rodadas iniciadas na janela; se o corte histórico for anterior à coleta, aplicar também o filtro de data de conclusão no extrato. O retorno da rota começa na primeira conclusão dentro da janela, e a taxa de acerto é geral. Para a hipótese de primeira atividade real ou de antes/depois da revisão, são necessários o histórico correspondente ou um extrato complementar.

O código e a publicação histórica estão confirmados. A resposta da homologação restrita e a disponibilidade dessa rota na última versão ainda precisam ser verificadas com acesso autorizado.


### Resultado da amostra local controlada

Em 28/11/2026 foi criada uma fixture sintética compatível com os campos dos schemas consultados. O cálculo é reproduzível por `dashboard/r3/hipoteses_amostra.py`, e o resultado versionado está em `dashboard/config/hipoteses-amostra-controlada.json`. O teste unitário oficial de `metricas-r2.ts` também foi executado localmente: **3 testes aprovados**.

| Situação | Hipóteses/métricas | Resultado técnico |
| --- | --- | --- |
| Amostra controlada | Quizzes concluídos | 80% (8/10). |
| Amostra controlada | Retorno semanal | 40% (2/5). |
| Amostra controlada | Retorno em sete dias | 40% (2/5). |
| Amostra controlada | Listas entregues até o prazo | 75% (15/20). |
| Parcial | Temas com mais erros | Osteologia 60%, Anatomia 40% e Neurologia 20%; falta a interpretação registrada de professor. |
| Parcial | Gamificação | XP, moedas, missões e loja foram calculados; ranking e avatar não possuem telemetria agregável. |
| Indisponível | Melhora após revisão | O sistema não registra o evento de revisão. |
| Indisponível | Aprovação e rejeição editorial | O sistema não registra decisão, responsável e data. |

Os quatro limiares atingidos demonstram apenas que as fórmulas e fontes conseguem produzir os indicadores no cenário controlado. Eles **não validam comportamento real**, pois a aplicação não ficou disponível ao público e os dados são sintéticos.

#### Registro de decisão B3 — uso de amostra controlada

**Causa:** não havia base de uso público nem acesso de leitura à base restrita de homologação para calcular as hipóteses com usuários reais.

**Análise:** manter tudo como indisponível ocultaria que parte das fórmulas e fontes já pode ser verificada. Tratar fixtures como usuários reais produziria uma conclusão enganosa.

**Decisão:** executar o teste existente da consulta agregada e criar uma fixture local determinística, identificando os resultados como “Amostra controlada” ou “Parcial”. Manter como “Indisponível” o que não possui evento rastreável no schema.

**Resultado:** quatro cálculos completos, dois parciais e dois indisponíveis, todos com versão, período, amostra, fonte e limitação explícitos. A validação das hipóteses de negócio continua pendente de dados reais.

### Deploy mais recente da Web informado pela equipe

Em **27/11/2026 às 16:31 (Brasília)**, o [job de homologação da Web](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/actions/runs/46057057220/job/140702018704) publicou no Netlify o [commit c1ba8d5](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/commit/c1ba8d5caf0f5b828534383c964ea52ee4e87483), correspondente ao merge do [PR #53](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/53). A etapa pós-deploy conferiu o SHA retornado por version.json e a resposta HTTP com a aplicação nas rotas /aluno/perfil e /aluno/perfil/avatar. A main da Web correspondia ao mesmo SHA na conferência.

O job comprova a versão publicada do frontend e a entrega do HTML nas duas rotas. A execução autenticada dos fluxos e os dados agregados das hipóteses do Canvas ainda não foram observados nessa versão. O SHA do frontend foi registrado aqui como referência de homologação; as colunas de versão avaliada do CSV ficam reservadas a medições efetivamente realizadas.


### Aceites por issue e vínculos do Sequenciador

Os 18 registros em dashboard/config/aceites.csv identificam as histórias e issues cuja aprovação pelo Hugo no [canal do Discord](https://discord.com/channels/1534181734655070248/1534181735703777372) foi confirmada por Brenno. A equipe também relata aprovações pela Neysa. Os registros individuais abaixo atribuem a aprovação ao Hugo conforme a identificação fornecida para esses envios. Os três lotes de novembro contêm uma resposta do PO a cada envio.

| Envio | Issues aprovadas | Data registrada do aceite |
| --- | --- | --- |
| Carlos, acompanhamento de alunos e listas | #205, #206, #207, #208, #209 | 16/11/2026 |
| Arthur, loja e itens de avatar | #199, #202, #203 | 16/11/2026 |
| Gabriel, casos OSCE | #195, #196, #197, #198 | 16/11/2026 |
| Carlos, visibilidade da personalização do avatar; Leticia, evolução e inatividade | #92, #82, #89 | Aprovações confirmadas por Brenno, sem data exata nas evidências consultadas |
| Henrique, XP; Matuda, missões diárias | #63, #84 | 19/10/2026 |
| Leticia, avatar padrão | #27 | 27/09/2026 |

As referências apontam para o canal porque os links das mensagens de resposta não foram fornecidos. Os IDs, títulos e destinos foram validados no GitHub. O [quadro do ZenHub](https://app.zenhub.com/workspaces/2026-2-anatoquizup-62c22d94edb2f3001765c363/board) não pôde ser carregado nesta sessão. O estado das issues no GitHub indica andamento de implementação e o aceite dos POs vem das evidências de produto.

Cada cartão do Sequenciador lista links separados para suas issues. A extensão semanal da US18 segue na [especificação das missões semanais](produto/missoes-semanais.md), com #83 e #84 para o recorte diário. Os vínculos dos cartões de relatórios e de resultados apontam para histórias relacionadas de acompanhamento, consulta e análise.
