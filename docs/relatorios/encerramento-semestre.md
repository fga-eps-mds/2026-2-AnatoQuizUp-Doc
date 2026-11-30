# Encerramento do semestre — AnatoQuizUp 2026.2

**Estado:** minuta para revisão da equipe, com evidências disponíveis até 30/11/2026. Não representa aceite dos Product Owners (POs), encerramento formal ou situação posterior ao corte. Atende às frentes [#141](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/141) e [#152](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/152).

## Escopo e balanço

O projeto desenvolve uma plataforma de apoio ao aprendizado de anatomia e casos clínicos. A [visão](../produto/visao.md), a [EAP](../produto/EAP.md) e o [roadmap](../produto/roadmap.md) registram objetivos, estrutura e planejamento. Para evitar duplicação, o balanço detalhado de histórias, decisões e limites está em [histórias planejadas × aceitas](historias-planejadas-aceitas.md); o de defeitos e mudanças está em [defeitos e mudanças identificados × corrigidos](defeitos-mudancas-identificados-corrigidos.md). Ambos foram integrados no [PR #353](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/pull/353).

No recorte documental de 28/11, o primeiro relatório registra 13 histórias de R3 como implementadas e aprovadas para desenvolvimento; **o aceite final estava em aberto**. O levantamento não equivale a uma conferência individual de cada deploy nem comprova aceite. A validação integrada da R2 exige conciliação com evidências posteriores. O segundo relatório utiliza um conjunto selecionado de PRs e informa que o total de defeitos do semestre e sua taxa de correção estão indisponíveis.

## Métricas e limites

Os dashboards de [R1 e R2](../dashboards.md) e de [R3](../dashboard-r3.md) preservam fontes e recortes. A [avaliação de qualidade](../qualidade/avaliacao-final.md) resume capturas verificáveis e lacunas sem afirmar que as versões atuais mantêm os mesmos resultados. O [plano de custos](../produto/plano-de-custos.md) e a planilha são fontes de esforço e EVM; não se deve misturar estimativas retrospectivas de R1/R2 com horas apontadas da R3. Há divergência de CPI entre o README e o contrato do dashboard: requer reconciliação antes de usar um valor como conclusão.

## Lições e pendências de encerramento

- Separar planejamento, implementação, implantação e aceite formal: os relatórios registram que PR integrado não comprova aceite dos POs.
- Preservar data, versão, unidade e fonte das medições; amostras e janelas diferentes não são automaticamente comparáveis.
- Tratar dados ausentes como indisponíveis e guardar limites e falhas junto dos resultados; ver [resultados de testes](../qualidade/resultados-testes.md) e [contratos do dashboard](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/CONTRATOS.md).
- Antes do encerramento formal, conferir evidências de aceite por história e versão, reconciliação do backlog e ZenHub, validação integrada, qualidade e riscos remanescentes. A presente minuta não confirma essas atividades.

## Como usamos IA neste semestre

O [registro individual de decisões de IA da R2](../MD_Template.md) descreve a intenção de registrar cinco ciclos e prever revisão humana, mas os campos de interação, decisão e evidências estão vazios. Não é possível identificar por esse arquivo quais respostas foram aceitas, corrigidas ou rejeitadas, quais ferramentas foram usadas em cada ciclo, nem extrapolar a experiência para toda a equipe e todo o semestre. A [arquitetura do chatbot OSCE](../arquitetura/chatbot-osce.md) descreve uso de IA na funcionalidade do produto; isso não comprova o uso de IA generativa pela equipe no processo de desenvolvimento.

**Lições propostas para revisão:** registrar propósito, ferramenta e data; verificar saídas contra fontes primárias; documentar correções e decisões humanas; proteger dados e observar as políticas aplicáveis. Estas são recomendações desta minuta, não uma política aprovada ou fatos históricos comprovados. A equipe precisa fornecer exemplos rastreáveis de acertos, erros e julgamento humano, além de confirmar ou aprovar as diretrizes éticas para concluir a retrospectiva da #152.

## Revisão e referências

Fontes: [relatório de histórias](historias-planejadas-aceitas.md), [relatório de defeitos](defeitos-mudancas-identificados-corrigidos.md), [roadmap](../produto/roadmap.md), [registro de IA](../MD_Template.md), [dashboard R3](../dashboard-r3.md) e [resultados de testes](../qualidade/resultados-testes.md). Autor e revisão independente: **pendentes de identificação e revisão humana**.

| Data | Versão | Alteração | Revisão |
| --- | --- | --- | --- |
| 30/11/2026 | 0.1 | Minuta documental de encerramento e levantamento das lacunas de IA | [Gabriel Freitas](https://github.com/gabrielfreitass1) |
