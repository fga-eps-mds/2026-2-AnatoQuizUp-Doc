# Defeitos e mudanças identificados × corrigidos — AnatoQuizUp 2026.2

## Introdução e metodologia

Este relatório examina defeitos, mudanças de requisitos e melhorias técnicas identificados nas fontes disponíveis até 30/11/2026. A unidade principal do inventário quantitativo é o **PR revisado**, identificado por repositório e número, pois o [CSV de classificação](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/defeitos_revisados.csv) registra PRs, não uma lista exaustiva de incidentes. Um defeito pode exigir vários PRs e um PR pode tratar vários problemas: portanto, contagens de PRs não são contagens de defeitos únicos. Não somar issues e PRs vinculados como eventos independentes.

Classificações: **defeito de produto**, comportamento incorreto; **mudança de requisito**, alteração de escopo ou regra solicitada; **melhoria técnica**, CI, infraestrutura, dependências ou proteção; **indeterminado**, classificação ainda dependente de confirmação. A categoria original `melhoria_produto` é apresentada como melhoria técnica de segurança, preservando a classificação da fonte. O CSV registra data de merge e revisão, mas não prova reteste em homologação ou aceite. A atribuição por release abaixo usa data do merge e os períodos do [roadmap](../produto/roadmap.md); é temporal, não comprova vínculo formal à release. PRs de 26/10 e datas limítrofes exigem confirmação do marco utilizado.

A coleta não representa todos os defeitos ou mudanças do semestre. Não foram consultados diretamente o estado atual do ZenHub, todos os repositórios remotos, incidentes não vinculados a PR ou resultados de reteste. Assim, o total identificado e a taxa global de correção são **indisponíveis**, não zero.

## Inventário de PRs revisados

Os 16 registros a seguir constam do CSV com data de merge e classificação revisada em 27/11. R1 corresponde ao período planejado até 27/09, com marco de entrega em 28/09; os PRs de 28/09 são apresentados como **marco R1**. R2 cobre 28/09–25/10 e R3 26/10–29/11. A classificação temporal dos itens no marco não determina em qual versão foram implantados.

| Componente / PR | Data | Recorte temporal | Classificação | Descrição e evidência |
| --- | --- | --- | --- | --- |
| Quiz-Service [#36](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/36) | 27/11 | R3 | Defeito de produto | Remove itens legados e reembolsa ATP |
| Quiz-Service [#12](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/12) | 21/10 | R2 | Melhoria técnica/DevOps | Seeds compilados e artefatos de CI |
| Quiz-Service [#11](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/11) | 16/10 | R2 | Melhoria técnica/DevOps | Relatórios de testes e métricas Sonar |
| Quiz-Service [#9](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/9) | 28/09 | Marco R1 | Melhoria técnica/DevOps | Limpeza de usos antes do reset em homologação |
| Quiz-Service [#8](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service/pull/8) | 28/09 | Marco R1 | Melhoria técnica/DevOps | Chave SonarCloud e repositório de documentação |
| Web [#42](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/42) | 23/11 | R3 | Defeito de produto | Valida aparência antes de persistir no navegador |
| Web [#53](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/53) | 27/11 | R3 | Indeterminado | Itens legados e fundo do avatar; verificar se o fundo é correção ou funcionalidade |
| Web [#13](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/13) | 15/10 | R2 | Melhoria técnica/DevOps | Configuração de métricas Sonar |
| Web [#29](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/29) | 27/10 | R3 | Indeterminado | Remove senha fixa de mock; confirmar exposição e classificação |
| Web [#16](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/16) | 21/10 | R2 | Defeito de produto | Unifica exibição da aparência salva |
| Web [#8](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/8) | 28/09 | Marco R1 | Defeito de produto | Acesso à personalização pela canetinha |
| Web [#9](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web/pull/9) | 28/09 | Marco R1 | Melhoria técnica/DevOps | Chave SonarCloud e repositório de documentação |
| BFF [#12](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/pull/12) | 23/10 | R2 | Melhoria técnica/DevOps | Correção de dependência vulnerável |
| BFF [#5](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF/pull/5) | 15/10 | R2 | Melhoria técnica de segurança | Limitação de requisições; CSV classifica como `melhoria_produto` |
| Usuario-Service [#5](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service/pull/5) | 21/10 | R2 | Defeito de produto | Persistência da aparência completa por aluno |
| Usuario-Service [#4](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service/pull/4) | 21/10 | R2 | Melhoria técnica de segurança | Limite de tentativas de login; CSV classifica como `melhoria_produto` |

## Mudanças de requisitos e pendências funcionais

Os registros seguintes são decisões ou necessidades de mudança, não devem ser somados aos 16 PRs como defeitos independentes. Sua data de decisão, implementação e aceite podem pertencer a releases diferentes.

| Mudança identificada | Fonte e contexto | Situação documentada / ação |
| --- | --- | --- |
| XP deslocado da R1 para R2 | [Roadmap — R1](../produto/roadmap.md) | Repriorização para integrar progressão ao estudo; [backlog R2](../backlog/release-2.md) registra código integrado e homologação pendente no corte |
| Roupas do avatar adiadas | [Backlog R1](../backlog/release-major-1.md) | Escopo parcial; conferir implementação e decisão posterior |
| Missões semanais | [Backlog R2](../backlog/release-2.md), [ata de 16/10](../reunioes/reuniao-16-10-26.md) | Regras aprovadas segundo os registros; em PR no corte de 26/10; verificar merge, deploy e comportamento |
| Revisão focada em erros | [Backlog R2](../backlog/release-2.md) | Parcial no corte; verificar integração posterior e retestar |
| Regras de inatividade de elo | [Issue #89](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/89), [ata de 19/10](../reunioes/reuniao-19-10-26.md) | Decisão de regra registrada; agendamento e teste integrado devem ser confirmados |
| Ajuda por IA na US11 | [Dashboard R3](../dashboard-r3.md) | Registro informa retirada da ajuda por IA e manutenção do campo Saiba mais; conferir rastreabilidade da decisão |

## Indicadores do recorte revisado

| Indicador | Resultado | Limite |
| --- | ---: | --- |
| PRs no CSV com registro de merge | 16/16 = **100%** | O conjunto já foi selecionado como PRs integrados; não é taxa de correção do projeto |
| PRs classificados como defeito de produto | 5/16 = **31,25%** | Unidades são PRs, não defeitos únicos; reteste não comprovado por este CSV |
| PRs de DevOps | 7/16 = **43,75%** | Inclui CI, Sonar, homologação e dependência |
| PRs de melhoria de produto na classificação original | 2/16 = **12,5%** | Ambos adicionam proteção de segurança; incluídos acima como melhoria técnica |
| PRs pendentes de classificação | 2/16 = **12,5%** | Web #29 e #53 |
| Defeitos identificados e corrigidos no semestre | **Indisponível** | Denominador abrangente, vínculo e reteste por defeito não disponíveis |
| Mudanças solicitadas e implementadas no semestre | **Indisponível** | Falta baseline completa de solicitações e decisão por versão |

Por componente, o CSV contém 7 PRs da Web, 5 do Quiz-Service, 2 do BFF e 2 do Usuario-Service, totalizando 16 registros.

## Análise crítica e conclusão

Os PRs classificados como defeito mostram correções de avatar e loja incorporadas segundo o CSV, mas não demonstram quantos problemas únicos foram identificados nem se foram retestados na versão entregue. O histórico de homologação também descreve limitações como imagens e itens sem efeito integrado; são pontos de investigação, e o estado atual não foi confirmado. As duas classificações pendentes podem alterar a distribuição do recorte, mas não devem ser antecipadas.

Para uma taxa válida, definir período e fontes completas; deduplicar por problema/solicitação; relacionar issue, PR, commit, release e teste; distinguir integrado, implantado, retestado e aceito; e manter os não resolvidos no denominador. Confirmar a classificação das mudanças com equipe e POs e registrar explicitamente itens sem evidência.

## Referências

[Classificação revisada de PRs](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/defeitos_revisados.csv) · [Dashboard R3](../dashboard-r3.md) · [Backlog R1](../backlog/release-major-1.md) · [Backlog R2](../backlog/release-2.md) · [Roadmap](../produto/roadmap.md) · [Homologação](../operacao/ambiente-homologacao.md) · [Validação R2](../qualidade/validacao-r2.md) · [ZenHub](https://app.zenhub.com/workspaces/2026-2-anatoquizup-62c22d94edb2f3001765c363/board).

## Histórico de versão

| Data | Versão | Registro | Revisão |
| --- | --- | --- | --- |
| 30/11/2026 | 0.1 | Inventário documental e indicadores do recorte revisado | Pendente |
