# Histórias planejadas × aceitas — AnatoQuizUp 2026.2

## Introdução e metodologia

Este relatório compara o planejamento de histórias das Releases 1, 2 e 3 com a implementação e as evidências de decisão dos Product Owners (POs), usando os registros disponíveis até 30/11/2026. É um levantamento documental, não uma nova rodada de homologação. O [backlog](../backlog/visao-geral.md), o [roadmap](../produto/roadmap.md), a [EAP](../produto/EAP.md), o [registro de aceites](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/aceites.csv) e a [validação do escopo R3](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/validacao-escopo.md) são as fontes principais. O registro de aceites consolida capturas do Discord e confirmações da equipe; os links ao Discord apontam para o canal, não para mensagens individuais. As gravações de reuniões no Teams citadas pela equipe expiraram. A consulta direta atual ao ZenHub e a conferência individual de todos os PRs e deploys não foram realizadas para este relatório.

**Critérios:** planejada significa incluída no recorte documentado da release; implementada significa que a fonte aponta implementação, com a ressalva de seu corte e critérios; aprovação da proposta é decisão sobre o escopo para desenvolvimento; **aceite final** exige decisão identificável do PO sobre a implementação avaliada. Issue fechada, PR integrado, protótipo ou aprovação da proposta não comprovam, isoladamente, aceite final. “Não comprovado” não significa rejeitado nem necessariamente não realizado. Os recortes históricos não são uma fotografia do estado remoto atual.

## Release 1 — identidade e loja

O [backlog detalhado da R1](../backlog/release-major-1.md) registra três histórias, uma concluída e duas parciais no recorte da release. A conclusão técnica ali registrada não identifica, por si só, aceite final de cada implementação.

| História planejada | Situação registrada | Evidência de decisão do PO | Aceite final da implementação |
| --- | --- | --- | --- |
| US01 — avatar padrão | Parcial | [Issue #27](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/27); registro de aprovação em 27/09 no [CSV](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/aceites.csv) | Não comprovado individualmente neste levantamento |
| US02 — personalização | Parcial; roupas adiadas | [Issue #26](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/26) | Não comprovado individualmente |
| US03 — loja e uso de itens | Concluída no backlog | [Detalhamento e PRs](../backlog/release-major-1.md) | Não comprovado individualmente |

## Release 2 — aprendizagem e progressão

O [backlog da R2](../backlog/release-2.md) é um retrato de 26/10 e declara que não constitui registro de aceite. A tabela inclui também US05, presente no backlog geral, e desagrega histórias agrupadas naquele documento. Para alterações posteriores, é necessária reconciliação com os PRs e a versão implantada.

| História | Implementação no registro histórico | Evidência de decisão e pendência de aceite final |
| --- | --- | --- |
| US04 — XP e nível | Integrada; homologação pendente | [Issue #63](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/63); aprovação da proposta registrada em 19/10; aceite integrado não comprovado |
| US05 — ranking | Herdada | Validar implementação e aceite no recorte da R2 |
| US06 e US07 — quiz e feedback | Fluxos herdados | Validar percurso integrado e registrar decisão |
| US08 — revisão de erros | Parcial em 26/10 | Conferir integração posterior e validar filtro de erros |
| US09 e US10 — listas e resultados | Herdadas | Validar jornada de professora e aluno |
| US16 — escolha do quiz | Parcial em 26/10 | Conferir disciplina e tratamento de opções sem questões |
| US18 — missões | Diárias integradas; semanais em PR no corte | [Issue #84](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/84); regras diárias validadas e semanais aprovadas segundo registro da equipe; comportamento implantado requer aceite |
| US19 — progresso | Implementação existente | Conferir dados reais e jornada em homologação |
| US20 e US23 — inatividade e elos | Código integrado; rotina agendada pendente no corte | [#89](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/89) e [#82](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/82); validar execução e aceite |

A [validação integrada da R2](../qualidade/validacao-r2.md) informa que, no registro de 26/10, os casos R2-01 a R2-09 não foram executados. Uma execução posterior pode existir, mas não foi identificada neste levantamento.

## Release 3 — recorte funcional

A [validação de escopo](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/validacao-escopo.md), datada de 28/11, registra 13 histórias funcionais de EP05, EP06 e EP07: 13 aprovadas para desenvolvimento e 13 implementadas; o aceite final estava em aberto. Os estados abaixo são os da fonte, não uma verificação independente de cada PR. A aprovação das propostas consta do [CSV de aceites](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/aceites.csv) e da [síntese de evidências](../dashboard-r3.md).

| Grupo | Histórias e issues | Implementação no painel | Aprovação da proposta | Aceite final no corte |
| --- | --- | --- | --- | --- |
| OSCE | US24–US27: [#195](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/195), [#196](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/196), [#197](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/197), [#198](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/198) | 4/4 | Registrada em 16/11 | Em aberto |
| Avatar e loja | US36–US39: [#199](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/199), [#202](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/202), [#203](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/203), [#281](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/281) | 4/4 | Registrada em 16/11 | Em aberto |
| Acompanhamento docente | US41–US45: [#205](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/205), [#206](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/206), [#207](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/207), [#208](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/208), [#209](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/209) | 5/5 | Registrada em 16/11 | Em aberto |

O backlog geral também relaciona US11, US12 e US13 à R3 como planejamento anterior. Não se deve somá-las automaticamente às 13 histórias acima: o escopo evoluiu e é necessário mapear sua relação com os épicos e histórias posteriores, inclusive a decisão sobre o piloto. A EAP registra que associação de épicos às releases deve ser conferida.

## Indicadores e desvios

| Recorte e indicador | Resultado | Interpretação |
| --- | ---: | --- |
| R1 — concluídas no backlog / histórias da R1 | 1/3 = **33,3%** | Duas parciais; não é percentual de aceite dos POs |
| R2 — implementação e aceite finais | **Indisponível** | As fontes agrupam histórias e usam recortes distintos; ausência de reconciliação impede denominador confiável |
| R3 — implementadas / planejadas | 13/13 = **100%** | Resultado do painel em 28/11; não equivale a aceite final |
| R3 — propostas aprovadas / planejadas | 13/13 = **100%** | Aprovação para desenvolvimento, segundo validação do painel |
| R1–R3 — aceite final / planejadas | **Indisponível** | Falta matriz completa por história, versão avaliada e decisão do PO; não inferir 0% |

A R1 apresentou adiamento de parte da personalização; na R2 o retrato registra funcionalidades herdadas, parciais e validação integrada pendente. Na R3 há evidência consolidada de implementação, mas o aceite final permanece separado. O relatório de EVM usa **6/11 itens** para R1 e **3/5 US** para R2, recortes distintos dos backlogs acima; não devem ser somados ou interpretados como o total de histórias aceitas.

## Conclusão e próximos passos

Para fechar a comparação, confirmar a baseline original e as alterações com histórico do ZenHub, vincular cada história a PR integrado e versão em homologação, executar os critérios de aceite e registrar decisão e data dos POs. Acompanhar separadamente histórias não aceitas, pendentes de avaliação e sem evidência. Revisar o mapeamento entre as histórias antigas e as 13 da R3 antes de calcular totais consolidados.

## Referências

[Backlog geral](../backlog/visao-geral.md) · [R1](../backlog/release-major-1.md) · [R2](../backlog/release-2.md) · [Roadmap](../produto/roadmap.md) · [EAP](../produto/EAP.md) · [Validação R2](../qualidade/validacao-r2.md) · [Validação R3](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/validacao-escopo.md) · [Aceites registrados](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/aceites.csv) · [Dashboard R3](../dashboard-r3.md) · [Quadro ZenHub](https://app.zenhub.com/workspaces/2026-2-anatoquizup-62c22d94edb2f3001765c363/board).

## Histórico de versão

| Data | Versão | Registro | Revisão |
| --- | --- | --- | --- |
| 30/11/2026 | 0.1 | Consolidação documental para revisão da equipe | Pendente |
