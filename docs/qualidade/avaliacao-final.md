# Avaliação de qualidade — evidências para o encerramento

**Estado:** avaliação preliminar, 30/11/2026; não é aceite de qualidade nem resultado de execução atual. Apoia [QUAL.03 #149](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/149) e o [épico #146](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/146), com dependências de [QUAL.01 #147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147) e [QUAL.02 #148](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/148). O [plano de qualidade](plano-qualidade-r3.md) é uma proposta ainda não aprovada.

## Síntese executiva e método

As capturas existentes registram testes e cobertura em versões específicas dos quatro repositórios. A cobertura unitária do BFF não representa sua suíte completa; o contrato registra falhas dos testes de proxy e lacuna de integração. Testes de sistema de outubro registram falhas e bloqueios. Não há base, nesta avaliação, para declarar conformidade geral, qualidade pedagógica ou aceite dos POs. A prioridade é revisar a coleta e as configurações, resolver ou registrar as lacunas de testes e validar o produto integrado.

Fontes: capturas Jest de 28 e 29/11/2026, [contratos do dashboard](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/CONTRATOS.md), [resultado de testes de sistema](resultados-testes.md), [validação da R2](validacao-r2.md), [relatório de defeitos](../relatorios/defeitos-mudancas-identificados-corrigidos.md) e [dashboard R3](../dashboard-r3.md). Valores abaixo reproduzem as fontes, sem nova execução. A [configuração de metas](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/metas.json) registra períodos planejados R1: 17/08–27/09, R2: 28/09–25/10 e R3: 26/10–29/11; datas planejadas não comprovam encerramento real. Os dados citados não esgotam as fontes das três releases.

## Capturas de testes da R3

Percentuais são os `pct` de cada captura Jest. A comparação direta é limitada por escopo de instrumentação, exclusões, nível de teste e datas diferentes. A meta de 90% de R3 existe no contrato, mas sua dimensão e aplicação não foram aprovadas neste plano; portanto, nenhuma captura é declarada conforme.

| Repositório e fonte | Data, branch e commit | Linhas | Comandos | Funções | Branches | Limite |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [Web](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/coletas-r3/jest/Web/jest-coverage-Web-11-29-2026.json) | 29/11, main `c1ba8d5` | 96% | 94,79% | 92,35% | 87,16% | Escopo e exclusões exigem auditoria |
| [BFF — unitário](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/coletas-r3/jest/BFF/unitario/jest-coverage-BFF-unitario-11-29-2026.json) | 29/11, main `58ac05d` | 92,64% | 92,70% | 82,97% | 83,58% | Somente unitário; suíte completa e integração pendentes |
| [Quiz-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/coletas-r3/jest/Quiz-Service/jest-coverage-Quiz-Service-11-28-2026-14-17-30.json) | 28/11, main `feb9996` | 98,36% | 98,23% | 98,16% | 92,88% | Banco de testes recriado, sem seed; exclusões a conferir |
| [Usuario-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/coletas-r3/jest/Usuario-Service/jest-coverage-Usuario-Service-11-29-2026.json) | 29/11, main `5b4966d` | 99,86% | 99,72% | 99,51% | 97,93% | Banco de testes recriado, sem seed; exclusões a conferir |

Os comandos, número de testes e horários constam das capturas. Esses resultados não estabelecem que as versões atuais ou o ambiente integrado tenham passado. O registro de testes de sistema de 21–23/10 documenta 9 aprovados, 2 falhos e 2 bloqueados em 13 casos; o deploy observado não foi vinculado à `main` atual. A validação da R2 informa R2-01 a R2-09 não executados no corte de 26/10; execução posterior deve ser procurada, não presumida.

## Outras dimensões e comparação entre releases

| Dimensão | Situação deste levantamento | Limite ou ação |
| --- | --- | --- |
| Duplicação e manutenibilidade | Capturas Sonar e mapeamento constam do contrato; comparação por repositório e release não consolidada aqui | Auditar exclusões e versões; rating de manutenibilidade ausente em algumas capturas |
| Segurança | Fontes e achados exigem consulta por repositório | Sem comparação de classificações nem conclusão sobre achados abertos neste levantamento |
| Confiabilidade | Há capturas de testes e falhas de sistema históricas | Execução automatizada não demonstra funcionamento integrado; rating Sonar pode estar ausente |
| CI e Quality Gates | Contrato descreve capturas de runs de 27/11 e limitações das primeiras tentativas reexecutadas | Não foi feita auditoria de workflows, gates e artefatos; resultados iniciais ausentes não devem ser inferidos |
| R1 e R2 | Existem dashboards e capturas históricas | Não se apresenta tendência entre releases sem reconciliar versões, escopo, exclusões e períodos |
| Produto e pedagogia | Métricas de produto exigem instrumentação válida | Resultados técnicos não comprovam qualidade pedagógica |

Não há pesos, faixas de atenção/crítica ou critérios de notas A–E aprovados para classificar esses resultados. Não há comparação de tendências sustentada por uma série homogênea neste documento. A ausência de dados não significa ausência de defeitos.

## Ações propostas para revisão

Prioridades abaixo são propostas desta análise, sem atribuição ou prazo aprovado; esforços devem ser estimados pela equipe. As issues são referências de acompanhamento, não prova de execução.

| Prioridade sugerida | Ação, impacto e evidência | Referência / dependência |
| --- | --- | --- |
| Alta | Reproduzir e investigar falhas do proxy e obter captura de integração e suíte completa do BFF; o recorte unitário não cobre esses fluxos. | [#147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147); [contrato](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/CONTRATOS.md) |
| Alta | Verificar os fluxos integrados e retestar falhas e bloqueios históricos na versão identificada do ambiente. | [Testes de sistema](resultados-testes.md), [validação R2](validacao-r2.md) |
| Alta | Auditar exclusões, relatórios, Quality Gates e coleta para não interpretar percentuais sem contexto. | [#147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147) |
| Média | Aprovar critérios de interpretação, periodicidade e responsáveis; conferir ISO e Q-Rapids antes de avaliar conformidade. | [#148](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/148) |
| Média | Reconciliar capturas históricas por versão e escopo; registrar lacunas e impedir comparação inválida. | [#149](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/149) |

Responsáveis, estimativas, prazos, classificação de risco e aprovação de cada ação permanecem pendentes. Vincular issues específicas de sustentação quando identificadas, sem presumir que as ações já foram realizadas.

## Revisão

Autor e revisor: pendentes de identificação. A síntese deve ser revista após auditoria, aprovação do plano e atualização das evidências.

| Data | Versão | Registro | Revisão |
| --- | --- | --- | --- |
| 30/11/2026 | 0.1 | Síntese preliminar de capturas e lacunas | [Gabriel Freitas](https://github.com/gabrielfreitass1) |
