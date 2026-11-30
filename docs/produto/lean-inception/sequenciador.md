# 9. Sequenciador de funcionalidades

## Contextualização

O sequenciador ordena possibilidades de produto em ondas. As regras escritas no mural limitam cada onda a **três cartões**, no máximo um vermelho, esforço agregado até **cinco E**, pelo menos quatro $ e quatro ♥ e dependências em ondas anteriores. A regra de distribuição pertence ao workshop; cumprir uma onda não é publicar uma release.

![Marcador do MVP no sequenciador](../../assets/images/lean-inception/figjam-mvp-marco.png) ![Cartão da onda 5 para geração de questões com imagens](../../assets/images/lean-inception/figjam-onda5.png)

*Recortes do sequenciador: o MVP vem após a onda 4; a onda 5 não foi executada.*

## Resultado produzido

| Onda no [quadro 8 original](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1283) | Cartões transcritos | Relação documental posterior |
| --- | --- | --- |
| 1 | Itens potencializadores da loja; criação/personalização de avatar; XP | Avatar e loja sustentaram R1; XP passou para R2, segundo o roadmap |
| 2 | Moedas por atividades; ranking; missões diárias, semanais e mensais | R2 selecionou progressão e missões diárias/semanais; mensais sem aceite registrado |
| 3 | Apoio de IA à criação de quiz/banco; listas; casos OSCE com chatbot | Base docente e OSCE pré-configurado implementado posteriormente; a geração assistida não significa publicação automática |
| 4 | Resultados de listas; relatório docente com métricas; novos itens para o avatar | Acompanhamento ampliado da R3 e refinamentos de avatar; alguns itens podem transitar entre releases |
| **Marco MVP** | Cartão preto “MVP” após a onda 4 | O MVP **planejado** abrange ondas 1–4 no [roadmap](../roadmap.md) e na [EAP](../EAP.md) |
| 5 | Geração de questões acompanhadas de imagens | Incremento posterior ao MVP **não realizado**; não confundir com exibir imagem já existente numa questão |

Uma anotação lateral acrescenta “gerenciar permissões” como dependência. Há outro cartão “incremento” antes da onda 5. Os cartões contêm ações de IA mais amplas que a implementação posterior do OSCE pré-configurado. A leitura do recorte combina [Canvas ampliado](canvas-mvp.md), roadmap e EAP com a [documentação da funcionalidade entregue](../../arquitetura/chatbot-osce.md).

## O que decidimos

O MVP de 2026.2 é construído cumulativamente pelas R1–R3, mas não há correspondência de uma onda para cada release. A R1 entregou loja e avatar em 28/09; XP foi repriorizado para R2. A R2 ainda precisava de homologação e aceite integrado no [registro de 26/10](../../qualidade/validacao-r2.md). R3 tem marco de 30/11 na [ata de 10/11](../../reunioes/reuniao%20%E2%80%94%2010-11-2026.md); a data não comprova aceite formal dos três ciclos. A implementação funcional do OSCE é descrita separadamente na [arquitetura](../../arquitetura/chatbot-osce.md).

## Impacto no projeto

O sequenciador orienta prioridade do [backlog](../../backlog/visao-geral.md), enquanto a [EAP](../EAP.md) organiza entregáveis e critérios de conclusão. O agrupamento da onda 3 não autoriza assumir geração automática de questões e chatbot contextual plenamente integrado. O OSCE pré-configurado funciona, e a onda 5 **não foi executada**.

## Evidências e histórico

[Quadro do sequenciador](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-1283) · [EAP v3.0](../EAP.md) · [roadmap](../roadmap.md) · [R2](../../backlog/release-2.md).

| Versão | Data | Registro | Autor/revisor |
| --- | --- | --- | --- |
| 1.0 | 29/11/2026 | Cinco ondas e reconciliação com releases | [Letícia Torres Soares](https://github.com/leticiatmartins); revisão não registrada |
