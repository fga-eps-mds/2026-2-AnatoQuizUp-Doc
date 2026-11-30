# 7. Revisão técnica, de negócio e UX

## Contextualização

A equipe comparou cartões de funcionalidade por esforço (**E**), valor de negócio (**$**), valor percebido de experiência (**♥**) e dificuldade técnica (fácil, médio, difícil). Esses sinais são estimativas relativas do workshop; não equivalem a horas, custo financeiro ou aceite do PO.

![Quadro completo da revisão técnica, de negócio e UX](../../assets/images/lean-inception/figjam-revisao.png)

*Classificação visual de dificuldade e marcações relativas de esforço, valor e experiência do workshop.*

## Resultado produzido

| Cartão do [quadro 7](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1252) | Marcações transcritas | Leitura para o plano |
| --- | --- | --- |
| Criar e personalizar avatar | EE; $$$; dois a três corações em cartões da área de gamificação | Valor percebido e esforço intermediário; associado à R1 e a melhorias posteriores |
| Receber moedas por atividades concluídas | E; $$; três corações em um cartão | Conectar recompensa a atividade verificável na R2 |
| Criar simulação OSCE | EEE; $$$; dois corações | Estimativa inicial de alto esforço; OSCE com três casos fixos já implementado |
| Tirar dúvidas durante quiz | EEE; $$$; três corações | Ideia distinta do OSCE; chat de ajuda existente não comprova a integração contextual da jornada |
| Gerar questões acompanhadas de imagens | EEE; $$$; três corações | Onda 5, posterior ao MVP |
| Criar lista de quiz | E; $$$; dois corações | Base docente herdada; revalidar integração e resultados |
| Relatório com métricas dos alunos | EE; $$; dois corações | Acompanhamento docente ampliado em R3 |
| Gerenciar permissões | E; $; um coração no cartão de revisão | Capacidade de apoio e controle de acesso |

A transcrição preserva as marcas de exemplos específicos. Card duplicado ou movido pode ter marcações diferentes em outra área; a página não consolida uma pontuação única sem ata de fechamento. A segunda área do quadro distribui cartões entre fácil, médio e difícil e registra dúvidas como **origem dos casos OSCE pré-definidos**, justificativa de respostas feita por IA ou pessoa e mecanismo de sinalização de respostas de IA. Uma decomposição posterior nomeia F1–F14, tarefas P/M/G e alguns tempos: está detalhada no [dimensionamento](dimensionamento.md).

## O que decidimos

O quadro registra avaliação relativa e perguntas a resolver, não uma tabela de compromissos de implementação. A [ata de 26/10](../../reunioes/reuniao-26-10-26.md) responde parcialmente à dúvida sobre OSCE: casos estruturados, rubricas, Gemini no curto prazo, sem fine-tuning e sem geração inicial de imagens clínicas. A [documentação de implementação](../../arquitetura/chatbot-osce.md) registra que a simulação com três casos, conversa e rubrica foi entregue. A [EAP](../EAP.md) mantém a alternativa de piloto pendente e deve ser reconciliada em revisão própria.

## Impacto no projeto

Esforço alto e dependências orientaram o [sequenciador](sequenciador.md). O backlog organiza histórias com prioridade MoSCoW, sem fazer conversão matemática das marcas E/$/♥. O painel pedagógico e a curadoria têm critérios de saída distintos na R3.

## Evidências e histórico

[Quadro 7 com cartões e classificação](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1252) · [ata de 26/10](../../reunioes/reuniao-26-10-26.md) · [roadmap](../roadmap.md).

| Versão | Data | Registro | Autor/revisor |
| --- | --- | --- | --- |
| 1.0 | 29/11/2026 | Critérios e amostra de cartões com dúvidas preservadas | [Letícia Torres Soares](https://github.com/leticiatmartins); revisão não registrada |
