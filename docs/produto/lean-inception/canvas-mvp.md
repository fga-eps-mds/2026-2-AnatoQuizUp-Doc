# 10. Canvas MVP

## Contextualização

O Canvas reúne pessoas, jornadas, recursos, resultados, métricas e restrições numa hipótese de versão utilizável. No [mural](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1312), ele aparece como **atividade 9**; a numeração 10 desta página resulta da separação editorial do [dimensionamento](dimensionamento.md).

![Cartão de 16 semanas do Canvas MVP](../../assets/images/lean-inception/figjam-canvas-prazo.png) ![Cartão de casos OSCE no FigJam](../../assets/images/lean-inception/figjam-osce.png)

*Cartões originais do Canvas e da revisão; o prazo e o OSCE são confrontados com as fontes posteriores.*

## Resultado produzido no quadro

| Componente | Conteúdo efetivamente registrado no [Canvas visual](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1312) |
| --- | --- |
| Pessoas | Mariana Alves (estudante), Dra. Laura Mendes (professora), Renata Oliveira (administração) |
| Proposta/hipóteses | Responder dúvidas durante quizzes, validar ensino ativo com gamificação e implementar ferramentas de administração; o quadro não apresenta protocolo fechado de experimento |
| Jornadas apontadas | Mariana responde quiz, recebe moedas, acessa loja e edita avatar; Laura cria listas; Renata concede ou retira permissões. As [quatro jornadas completas](jornadas.md) detalham possibilidades além desse recorte |
| Funcionalidades em cartões | Avatar, XP, moedas, ranking, loja, permissões, apoio durante quiz e caso OSCE; o OSCE foi posteriormente implementado no recorte de três casos pré-configurados |
| Resultados esperados | Concluir quizzes com feedback e revisão; melhorar desempenho após revisão; aumentar frequência/retorno; professora identificar dificuldades; conteúdo publicado após validação humana |
| Métricas | Percentual de quizzes concluídos; acerto inicial e após revisão; ativos e retorno semanal; retorno após primeira atividade; listas atribuídas/concluídas; tópicos com maior erro; conteúdo aprovado/rejeitado; uso de XP, moedas, missões, ranking, loja e avatar |
| Cronograma/custo no cartão | “4 meses (16 semanas)”; releases em 28/09, 26/10 e 30/11; custo de IA e hospedagem **sem valor monetário** no quadro |
| Retirada explícita | Nota no cartão “filtrar questões por tipo”: professor solicitou retirar das funcionalidades do Canvas |

## Recorte consolidado após o workshop

O [roadmap](../roadmap.md) e a [EAP 3.0](../EAP.md) registram **três ciclos para o MVP ampliado**: (1) quiz, explicação, revisão de erros e progresso; (2) XP/moedas, missões, ranking, loja e avatar associados ao estudo; (3) questões validadas, listas para turmas e resultados para a professora. Autenticação, permissões, eventos de métrica e curadoria são capacidades de apoio. O OSCE pré-configurado **já foi implementado e funciona**, com três casos, conversa textual e feedback. A EAP ainda registra a escolha entre OSCE e chatbot como pendente e precisa de revisão própria. A onda 5 **não foi realizada**; geração de questões com imagens e autoria dinâmica de casos permanecem fora da entrega comprovada. Esse recorte é evolução documental do Canvas, não transcrição literal de todos os cartões do quadro.

## Hipóteses, métricas e limite da validação

| Hipótese de negócio explicitada/inferida como hipótese a testar | Métricas do quadro | Limitação atual |
| --- | --- | --- |
| Estudantes conseguem usar quiz e revisão para estudar continuamente | Conclusão, acerto inicial versus revisão, retorno semanal | Indicadores listados; meta quantitativa e janela não aprovadas no quadro |
| Recompensas ligadas a ações educacionais estimulam prática | Ativos/retorno e uso de XP, moedas, missões, ranking, loja e avatar | Correlação não comprova causalidade; comparar uso com atividades de estudo |
| Professora utiliza listas e resultados para adaptar atividades | Listas aplicadas/concluídas e temas de maior erro | Necessária evidência de decisão docente baseada nos dados |
| Conteúdo com apoio de IA pode manter qualidade por revisão humana | Aprovados/rejeitados e status antes da publicação | Medir também desvios e falhas; fluxo da R3 ainda exige aceite |

As redações da primeira coluna são **formulações analíticas para planejar a validação**, derivadas dos resultados e métricas do quadro; não são frases atribuídas como citação aos POs. O quadro não define amostra, metas ou instrumento de entrevista. A validação do MVP depende de registros de uso e decisão formal, não da existência dos cartões.

## O que decidimos e impacto no projeto

O Canvas ancora o [escopo da visão](../visao.md). As ondas 1–4 informam seleção de funcionalidades; as R1–R3 representam incrementos cumulativos, com evidências próprias na [EAP](../EAP.md). O [backlog](../../backlog/visao-geral.md) contém itens herdados e estados de integração; a [validação R2](../../qualidade/validacao-r2.md) ainda não registrava execução completa dos casos ponta a ponta. Portanto, **MVP planejado não deve ser apresentado como MVP entregue ou aceito**.

Há uma divergência de prazo: **16 semanas** no cartão do Canvas e **18 semanas** no [plano de custos](../plano-de-custos.md), que distingue 15 semanas de releases mais uma inicial e duas finais. O roadmap contém períodos de R1 a R3 e encerramento até 14/12; a ata de 10/11 fixa 30/11 como marco de entrega da R3. O Canvas menciona custo de IA e hospedagem sem número, enquanto o plano estima **R$ 70.834,12** para o semestre com premissas explícitas e **R$ 59.028,43** para R1–R3. Esses montantes são estimativas do plano de custos, não valores aprovados no Canvas. A ata técnica de 26/10 escolheu Gemini; a [documentação posterior da arquitetura](../../arquitetura/chatbot-osce.md) registra a implementação funcional do OSCE. A redação anterior da EAP sobre alternativa de piloto ainda precisa ser reconciliada.

## Evidências e histórico

[Quadro 9 no FigJam](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1312) · [Canvas de 2026.1](https://github.com/fga-eps-mds/2026-1-AnatoQuizUp-Doc/blob/main/docs/produto/lean_inception.md) · [roadmap](../roadmap.md) · [custos](../plano-de-custos.md) · [EAP](../EAP.md) · [ata técnica](../../reunioes/reuniao-26-10-26.md). As metas de 2026.1 pertencem à linha histórica anterior e não foram replicadas neste Canvas.

| Versão | Data | Registro | Autor/revisor |
| --- | --- | --- | --- |
| 1.0 | 29/11/2026 | Transcrição do Canvas e comparação com planejamento posterior | [Letícia Torres Soares](https://github.com/leticiatmartins); revisão não registrada |
