# Visão do Produto — AnatoQuizUp 2026.2

## Contexto e problema

O AnatoQuizUp é uma plataforma educacional para o estudo de anatomia aplicada à radiologia. Na [atividade colaborativa de visão](lean-inception/visao-colaborativa.md), estudantes da área da saúde relataram dificuldade para encontrar questões gratuitas e para praticar casos clínicos no formato OSCE fora das atividades presenciais. Professoras e professores apontaram a necessidade de maior participação dos estudantes, menor esforço na elaboração de questões e casos e melhor acompanhamento das dificuldades de aprendizagem. Esses são problemas registrados no workshop, não resultados de pesquisa de campo quantificados.

A [equipe de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Doc/blob/main/docs/produto/lean_inception.md) entregou uma base com cadastro, questões, quiz, turmas e listas, além de recursos de gamificação. A evolução de 2026.2 organiza essas capacidades em ciclos completos de estudo, recompensa e acompanhamento. A comparação com Duolingo, Aprender3 e bancos pagos aparece como referência nos cartões da visão; o mural não contém análise comparativa de mercado que permita afirmar superioridade funcional mensurada.

## Visão de longo prazo e objetivo do semestre

**Visão de longo prazo.** Oferecer uma experiência de prática contínua de anatomia radiológica que associe questões e casos a explicações, progressão e acompanhamento docente, preservando a revisão humana de conteúdo produzido com apoio de IA. A [declaração original](lean-inception/visao-colaborativa.md) expressa essa ambição, inclusive chatbot, casos OSCE e imagens; ela não define, por si só, a data de entrega desses recursos.

**Objetivo de 2026.2.** Integrar o legado com avatar, loja, percurso de quiz e feedback, progressão ligada às atividades e uso docente de listas e resultados. O [roadmap](roadmap.md) distribui esse trabalho em R1, R2 e R3. A simulação OSCE pré-configurada já funciona no produto: há três casos, conversa em texto e feedback baseado em rubrica, conforme a [documentação de implementação](../arquitetura/chatbot-osce.md). A EAP ainda descreve a escolha entre OSCE e chatbot como pendente; essa divergência documental exige atualização pela equipe responsável. O objetivo é ter um MVP demonstrável e medido, não apenas uma lista de telas.

**Resultado esperado do MVP.** Demonstrar as jornadas de estudante e professora de ponta a ponta; observar conclusão de quizzes, retorno, revisão de erros, uso pedagógico dos resultados e associação entre estudo e gamificação. O [Canvas MVP](lean-inception/canvas-mvp.md) lista as métricas; nenhuma meta numérica de 2026.2 foi identificada no quadro.

## Público-alvo

| Perfil/persona | Necessidade principal | Como o produto pretende atender |
| --- | --- | --- |
| [Mariana Alves](lean-inception/personas.md), estudante de Medicina | Revisar de forma acessível, compreender erros e praticar anatomia aplicada, inclusive pelo celular | Quizzes, explicações, revisão de erros e progresso; simulação OSCE pré-configurada já implementada, com casos fixos e feedback; novas formas de autoria e imagens clínicas são evolução |
| [Dra. Laura Mendes](lean-inception/personas.md), professora | Elaborar e selecionar atividades confiáveis e identificar dificuldades da turma | Curadoria humana, listas para turmas e resultados individuais e coletivos, sujeitos a validação integrada |
| [Renata Oliveira](lean-inception/personas.md), administradora | Controlar acessos e acompanhar a integridade da plataforma e dos recursos de IA | Permissões e gestão administrativa; o fluxo completo de monitoramento de IA da jornada não está comprometido no MVP |

Os nomes e papéis constam do [FigJam](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=103-890). O foco principal do MVP recai sobre aprendizagem, gamificação e uso pedagógico; administração fornece capacidade de apoio.

## Proposta de valor e estados das capacidades

O produto reúne exercícios de anatomia radiológica, retorno sobre respostas, recompensas ligadas ao estudo e instrumentos para que a professora organize atividades e observe resultados. A gratuidade e a supervisão especializada de conteúdo são princípios registrados no mural. A capacidade de geração por IA e os casos clínicos ampliam essa proposta, mas exigem recorte e avaliação próprios.

| Capacidade | Estado documental em 2026.2 | Evidência |
| --- | --- | --- |
| Cadastro, quizzes, turmas, listas, ranking e outras bases | Herdadas de 2026.1; sua existência não prova integração ou aceite atual | [Backlog](../backlog/visao-geral.md), [R2](../backlog/release-2.md) |
| Avatar, loja e inventário | Escopo da R1; roadmap registra conclusão em 28/09, com refinamentos posteriores | [R1](../backlog/release-major-1.md), [EAP](EAP.md) |
| XP, moedas, missões e revisão de erros | R2; há implementação parcial ou herdada e verificação integrada pendente no retrato consultado | [R2](../backlog/release-2.md), [validação](../qualidade/validacao-r2.md) |
| Resultados ampliados, curadoria e permissões | Planejamento da R3; verificar implantação e aceite por história | [EAP](EAP.md), [roadmap](roadmap.md) |
| OSCE pré-configurado | Implementado e funcional com três casos fixos, paciente simulado em texto e avaliação por rubrica; isso não comprova, por si, o aceite formal da R3 | [Implementação](../arquitetura/chatbot-osce.md), [ata 26/10](../reunioes/reuniao-26-10-26.md) |
| Chat de ajuda e chatbot contextual | O chat de ajuda existe no BFF; a integração contextual à jornada de estudo tem escopo próprio, não é a alternativa ainda por selecionar para justificar o OSCE já entregue | [Implementação OSCE](../arquitetura/chatbot-osce.md), [EAP com estado anterior](EAP.md) |
| Paciente virtual completo e questões geradas com imagens | Horizontes posteriores ao MVP; questão com imagem existente no quiz é conceito distinto da geração de imagens pela IA | [Sequenciador](lean-inception/sequenciador.md), [backlog](../backlog/visao-geral.md) |

## Delimitação do escopo

**Dentro do recorte planejado do MVP:** ondas 1–4 como ordem de valor; integração cumulativa de R1–R3; os três ciclos de aprendizagem, gamificação e professora; autenticação, permissões, registros e curadoria como capacidades de apoio; simulação OSCE pré-configurada já implementada. A [EAP 3.0](EAP.md) define os pacotes verificáveis de produto, infraestrutura, documentação e dashboard do projeto. O painel analítico do **projeto** na EAP 1.5 não é o painel pedagógico da professora na EAP 1.4.3.1.

**Planejado para o semestre, sujeito a refinamento:** evolução de roupas e visibilidade do avatar, missões semanais, seleção por disciplina, revisão focada nos erros, consulta docente mais completa e curadoria. Itens `Should` podem ser adiados segundo capacidade e decisão documentada; a presença no backlog não comprova compromisso aprovado pelo PO.

**Posterior ao MVP e não realizado até esta revisão:** onda 5 (geração de questões acompanhadas de imagens). Autoria docente de casos, geração aberta de casos e imagens clínicas não integram a primeira versão funcional do OSCE. **Fora do recorte atual:** missões mensais sem aprovação registrada e filtro por tipo de questão retirado do Canvas por observação no próprio quadro. O produto também não substitui supervisão docente ou validação especializada.

## Critérios de sucesso e medição

Os indicadores abaixo são os cartões do [Canvas MVP](lean-inception/canvas-mvp.md). As formas de medição são propostas de operacionalização, a validar antes da coleta; o quadro não traz metas numéricas nem denominadores aprovados.

| Objetivo de validação | Métrica do Canvas | Forma de medição proposta | Meta e evidência |
| --- | --- | --- | --- |
| Completar o estudo | Percentual de quizzes concluídos | Conclusões / inícios no mesmo período e coorte | Meta não definida; eventos de quiz e [roteiro R2](../qualidade/validacao-r2.md) |
| Observar aprendizado após revisão | Acerto inicial comparado ao acerto após revisão | Comparar tentativas de um mesmo conjunto de questões por estudante | Meta não definida; respostas e histórico; efeito causal não demonstrado por comparação simples |
| Acompanhar uso continuado | Estudantes ativos, retorno semanal e retorno após primeira atividade | Identificadores únicos por semana e retorno após a primeira conclusão, com janela definida | Meta não definida; eventos de acesso e atividade |
| Apoiar a professora | Listas atribuídas/concluídas; tópicos com maior incidência de erro | Listas por turma e respostas por tema, respeitando permissões | Meta não definida; listas e resultados |
| Confirmar curadoria | Conteúdos aprovados/rejeitados | Contagens por status de revisão humana | Meta não definida; registros de curadoria ainda a verificar |
| Associar engajamento ao estudo | Uso de XP, moedas, missões, ranking, loja e avatar | Eventos de atividade e recompensa na mesma conta e período | Meta não definida; registros de progressão e loja |

Os números de 100 estudantes, 10 docentes, 1.000 respostas e 50 questões pertencem ao [Canvas de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Doc/blob/main/docs/produto/lean_inception.md); não foram transferidos para o Canvas de 2026.2. A coleta exige versões implantadas e período de observação identificados.

## Relação com a Lean Inception

A [visão colaborativa](lean-inception/visao-colaborativa.md), os [quadrantes](lean-inception/e-nao-e-faz-nao-faz.md), [objetivos](lean-inception/objetivos.md), [personas](lean-inception/personas.md) e [jornadas](lean-inception/jornadas.md) descrevem a necessidade. O [brainstorming](lean-inception/brainstorming.md), a [revisão](lean-inception/revisao.md), o [dimensionamento](lean-inception/dimensionamento.md) e o [sequenciador](lean-inception/sequenciador.md) informam as escolhas. O [Canvas MVP](lean-inception/canvas-mvp.md) reúne o recorte e suas hipóteses; roadmap, backlog e EAP registram as mudanças posteriores.

## Histórico de versões

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 13/09/2026 | 1.0 | Criação da visão do produto com base no direcionamento consolidado na Lean Inception | [leticiatmartins](https://github.com/leticiatmartins) | [João Paulo Lima](https://github.com/jpaulohe4rt) ([PR #12](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/pull/12)) |
| 14/09/2026 | 1.1 | Revisão textual e validação do conteúdo | [João Paulo Lima](https://github.com/jpaulohe4rt) | [João Paulo Lima](https://github.com/jpaulohe4rt) ([PR #12](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/pull/12)) |
| 29/11/2026 | 2.0 | Reestruturação, fontes, escopo e critérios de sucesso | [Letícia Torres Soares](https://github.com/leticiatmartins) | — |
