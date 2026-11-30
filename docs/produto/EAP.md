# Estrutura Analítica do Projeto (EAP) — AnatoQuizUp 2026.2

| Campo | Informação |
| --- | --- |
| Projeto | Evolução do AnatoQuizUp em 2026.2 |
| Versão | 3.0 |
| Data | 29/11/2026 |
| Responsável | Equipe AnatoQuizUp 2026.2 |
| Rastreabilidade | [EAP anterior, #67](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/67) · [Revisão para R3, #137](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/137) |

## 1. Objetivo do documento

Esta EAP organiza as entregas de produto, documentação, ambientes e análise do projeto AnatoQuizUp 2026.2. O primeiro nível acompanha os grupos visíveis em [Goals & Planning do ZenHub](https://app.zenhub.com/workspaces/2026-2-anatoquizup-62c22d94edb2f3001765c363/board); o detalhamento usa as issues, o [backlog](../backlog/visao-geral.md), o [roadmap](roadmap.md) e a [Lean Inception](lean_inception.md). Ela descreve escopo planejado, sem declarar uma funcionalidade entregue apenas porque consta de uma issue ou do sequenciador.

## 2. Regras de construção

- **Regra dos 100% e exclusividade:** cada entrega conhecida tem um único pacote principal. Qualidade da infraestrutura, evidência de aceite de uma release e indicadores do dashboard têm destinos diferentes, embora se relacionem.
- **Entregáveis verificáveis:** os nomes designam resultados; tarefas, reuniões, PRs e sprints são meios ou evidências.
- **Codificação:** `1` identifica o projeto; `1.x` identifica grupos; `1.x.y` e `1.x.y.z` representam decomposições. Os códigos registrados nas issues são preservados; o código `1.5` é uma **proposta** para o grupo Dashboard, cujo número não aparece no print.
- **Detalhamento progressivo:** um pacote condicional ou sem definição suficiente conserva sua pendência explícita. Seu detalhamento só muda mediante decisão registrada no backlog e no ZenHub.
- **Estado separado de escopo:** planejado, implementado, testado em homologação e aceito pelos Product Owners são estados distintos. Percentuais do ZenHub não demonstram aceite.

## 3. Artefato visual

O diagrama apresenta os grupos e as subdivisões confirmadas por issues e documentação. `1.5` está proposto para a iniciativa de dashboard, enquanto a numeração de MVP/R1–R3 precisa de conferência nos níveis recolhidos do ZenHub. As tabelas abaixo constituem o dicionário dos pacotes.

```mermaid
flowchart TB
    P["1 AnatoQuizUp 2026.2"]
    P --> V["1.1 Visão do Produto (Lean Inception)"]
    P --> D["1.2 Documentação do projeto"]
    P --> A["1.3 Ambientes, implantação e disponibilização das releases"]
    P --> M["1.4 MVP"]
    P --> DA["1.5 Dashboard Analítico do AnatoQuizUp · código proposto"]
    D --> DG["1.2.1 Documentos de gestão"]
    D --> DT["1.2.2 Documentos técnicos"]
    D --> DE["1.2.3 Documentos de equipe"]
    A --> AR["1.3.1 Repositórios configurados"]
    A --> AC["1.3.2 Pipeline CI/CD"]
    A --> AI["1.3.3 Ambientes e releases disponibilizados"]
    M --> R1["1.4.1 R1"]
    M --> R2["1.4.2 R2"]
    M --> R3["1.4.3 R3"]
    DA --> DR1["1.5.1 DA-R1"]
    DA --> DR2["1.5.2 DA-R2"]
    DA --> DR3["1.5.3 DA-R3"]
```

As cinco ondas do sequenciador são critérios de priorização; **não** são filhos da EAP nem equivalem automaticamente às releases. O MVP ampliado considera as ondas 1–4; a geração de questões com imagens da onda 5 permanece fora do compromisso mínimo documentado.

## 4. Visão geral

| Código | Grupo de entrega | Resultado e fonte |
| :---: | --- | --- |
| 1.1 | Visão do Produto (Lean Inception) | Escopo, planejamento de releases, protótipos e identidade; [#126](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/126). |
| 1.2 | Documentação do projeto | Artefatos de gestão, técnicos e da equipe; [#131](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/131). |
| 1.3 | Ambientes, implantação e disponibilização das releases | Repositórios configurados, CI/CD e ambientes integrados; [#153](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/153). |
| 1.4 | MVP | Incrementos R1, R2 e R3 visíveis no print; [agrupador #19](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/19). Numeração dos filhos proposta conforme a ordem exibida. |
| 1.5* | Dashboard Analítico do AnatoQuizUp | Evoluções DA-R1, DA-R2 e DA-R3; [#167](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/167). *Código a confirmar no ZenHub.* |

## 5. Decomposição detalhada

**Critério de conclusão nas tabelas:** define a evidência necessária para fechar o pacote; não afirma que a evidência já existe.

### 1.1 Visão do Produto (Lean Inception)

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.1.1 | Backlog do Produto | Épicos, histórias, critérios e prioridades coerentes com o Canvas MVP; cada história refinada deve apontar para issue e release ou ser identificada como posterior. | [#127](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/127), [backlog](../backlog/visao-geral.md) |
| 1.1.2 | Cronograma e planejamento de releases | Roadmap com marcos, foco, escopo, critérios de saída e decisões de repriorização registradas. | [#128](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/128), [roadmap](roadmap.md) |
| 1.1.3 | Protótipos de alta fidelidade | Fluxos priorizados prototipados e vinculados às respectivas histórias; decisão de validação registrada quando houver. | [#129](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/129), [FigJam](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=17142-1766) |
| 1.1.4 | Identidade visual | Referência de aparência do AnatoQuizUp e ativos de interface documentados e aplicáveis ao produto; conferir o artefato real antes de declarar o pacote concluído. | [#130](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/130) |

A [Lean Inception](lean_inception.md) conserva visão, personas, jornadas, Canvas MVP e sequenciador como base do grupo 1.1. Sua existência não comprova que todos os itens 1.1.1–1.1.4 foram validados.

### 1.2 Documentação do projeto

#### 1.2.1 Documentos de gestão

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.2.1.1 | Registro do projeto e do parceiro | Problema, parceria e interlocutores do AnatoQuizUp identificados em registro verificável. | [#135](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/135) |
| 1.2.1.2 | EAP | Documento e artefato visual coerentes com os pacotes do ZenHub; divergências e decisões registradas. | [#136](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/136), [#137](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/137) |
| 1.2.1.3 | Plano de custos e EVM ágil | Premissas, registros e cálculo de custo e indicadores gerenciais reproduzíveis. | [#138](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/138), [plano](plano-de-custos.md) |
| 1.2.1.4 | Análise planejado × realizado | Comparação de escopo, prazo, custo e qualidade com fonte dos dados e explicação dos desvios. | [#139](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/139) |
| 1.2.1.5 | Matriz de riscos | Riscos com probabilidade, impacto, resposta e acompanhamento documentados. | [#140](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/140), [plano](plano-de-riscos.md) |
| 1.2.1.6 | Relatório de encerramento | Balanço de entregas, pendências e aprendizado, incluindo avaliação do uso de IA, disponibilizado ao término do projeto. | [#141](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/141) |

#### 1.2.2 Documentos técnicos

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.2.2.1 | Diagnóstico do ecossistema herdado | Componentes herdados, limitações e backlog técnico identificados e rastreados. | [#142](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/142) |
| 1.2.2.2 | Documento de arquitetura | Relações entre Web, BFF e serviços, dados, implantação e decisões arquiteturais documentadas conforme a implementação. | [#143](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/143), [visão geral](../arquitetura/visao-geral.md) |
| 1.2.2.3 | Fluxo de trabalho | Regras de issues, branches, revisão e integração acessíveis e coerentes com a prática do time. | [#144](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/144), [contribuição](../contribuicao/branches.md) |
| 1.2.2.4 | Gerência de configuração | Estratégia de versão, configurações, releases e vínculo entre código e implantação registrados. | [#145](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/145) |
| 1.2.2.5 | Avaliação final da qualidade | Plano, métricas coletadas, limitações, avaliação e plano de ação publicados; relatório de testes e cobertura vinculados quando disponíveis. | [#146](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/146), [#147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147), [#148](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/148), [#149](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/149) |
| 1.2.2.6 | Manual de instalação do produto | Pré-requisitos, configuração e execução local verificáveis para os componentes existentes. | [#150](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/150) |

#### 1.2.3 Documentos de equipe

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.2.3.1 | Plano de comunicação e lideranças | Canais, cerimônias, papéis e eventual rodízio de lideranças documentados. Código listado em #134; não há issue específica confirmada. | [#134](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/134) |
| 1.2.3.2 | Quadro de conhecimento e pareamentos | Conhecimento por integrante/repositório e estratégia de pareamento documentados. **#151 contém o código `1.2.3.1` no título e `1.2.3.2` no corpo; corrigir vínculo no ZenHub antes do aceite.** | [#151](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/151), [quadro](../metodologia/quadro-conhecimento.md) |
| 1.2.3.3 | Retrospectiva crítica do uso de IA | Acertos, erros, decisões humanas e lições sobre ferramentas de IA registrados. **#152 traz `1.2.3.2` no título; #134 aponta `1.2.3.3`.** | [#152](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/152) |

### 1.3 Ambientes, implantação e disponibilização das releases

O [épico AMB.EP01 #160](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/160) operacionaliza os três pacotes abaixo; não é uma segunda cópia da entrega. A [initiative #171](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/171), chamada “Plataforma e Infraestrutura”, abrange temas correlatos, mas sua relação exata com #153 deve ser conciliada no ZenHub.

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.3.1 | Repositórios migrados e configurados | Web, BFF, Quiz-Service, Usuario-Service e Doc com configurações, exemplos de ambiente e instruções válidas para 2026.2. | [#161](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/161) |
| 1.3.2 | Pipeline CI/CD | Fluxos de build, testes, análise de qualidade, segurança e publicação verificáveis, com registro de execução e falhas. | [#162](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/162) |
| 1.3.3 | Ambientes integrados e releases disponibilizadas | Stack local reproduzível; componentes em homologação com health checks, versão identificável, roteiro de implantação e rollback. Inclui infraestrutura da suíte E2E; aceite funcional de cada release fica em 1.4. | [#163](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/163), [#277](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/277), [homologação](../operacao/ambiente-homologacao.md) |

### 1.4 MVP — incrementos do produto

Os três incrementos são cumulativos; cada linha abaixo é um **resultado a verificar**, não uma afirmação de conclusão. EP01–EP06 são áreas funcionais descritas no [backlog](../backlog/visao-geral.md). Sua associação ao pacote de release deve ser confirmada pelas histórias e pelo planejamento atual; o mesmo épico pode contribuir para mais de uma release, sem duplicar uma entrega.

#### 1.4.1 Release 1 — avatar e loja

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.4.1.1 | Avatar e personalização | Avatar padrão e aparência alterável; verificar persistência, posse e exibição dos itens previstos no recorte da R1. | [US01 #27](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/27), [US02 #26](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/26), [R1](../backlog/release-major-1.md) |
| 1.4.1.2 | Loja e inventário | Compra, registro da posse e uso de itens/potencializadores conforme regras da R1; conferir o fluxo integrado. | [US03](../backlog/release-major-1.md), [R1](../backlog/release-major-1.md) |
| 1.4.1.3 | Evidência de entrega da R1 | Escopo, integrações, testes e decisão da release registrados; refinamentos posteriores permanecem rastreados separadamente. | [R1](../backlog/release-major-1.md), [roadmap](roadmap.md) |

O [roadmap](roadmap.md) registra R1 concluída em 28/09/2026. XP foi repriorizado para R2; roupas e melhorias posteriores de avatar precisam manter sua própria rastreabilidade, sem alterar retroativamente o aceite de R1.

#### 1.4.2 Release 2 — aprendizagem e progressão

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.4.2.1 | Percurso de quiz e feedback | Seleção de tema/nível, questões, resposta e explicação operando de ponta a ponta; verificar escolha de disciplina, revisão focada em erros e dados reais. | US06–US08, US16; [R2](../backlog/release-2.md) |
| 1.4.2.2 | Progressão e gamificação | XP, moedas, ranking, missões e elos coerentes com atividades educacionais e sem crédito duplicado; missões mensais ficam fora do recorte não aprovado. | US04, US05, US18, US20, US23; [#62](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/62), [R2](../backlog/release-2.md) |
| 1.4.2.3 | Base pedagógica e progresso | Listas atribuídas às turmas, resultados consultáveis e progresso do aluno com dados verificáveis. | US09, US10, US19; [R2](../backlog/release-2.md) |
| 1.4.2.4 | Evidência de validação da R2 | Versões em homologação, execução integrada, defeitos e decisão dos POs registrados. Código integrado isoladamente não satisfaz o pacote. | [#21](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/21), [validação](../qualidade/validacao-r2.md) |

O [registro detalhado da R2](../backlog/release-2.md) distingue implementação, parte herdada e aceite pendente. As pendências da R2 transitam para o acompanhamento da R3 sem serem contabilizadas duas vezes nesta EAP.

#### 1.4.3 Release 3 — ciclo da professora e validação do MVP

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.4.3.1 | Acompanhamento pedagógico ampliado | Professora consulta resultados individuais/coletivos, histórico, listas e pontos de dificuldade conforme critérios aprovados; protótipo ou issue aberta não demonstram implementação. | [EP07 #204](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/204), US41–US45 |
| 1.4.3.2 | Curadoria e controle de acesso | Conteúdo com situação de validação e permissões por perfil verificáveis no fluxo integrado; detalhar o alcance da curadoria junto aos POs. | US12, US14; [backlog](../backlog/visao-geral.md) |
| 1.4.3.3 | Piloto avançado selecionado | **Um** caso OSCE pré-configurado **ou** chatbot contextual integrado, com hipótese, métrica e decisão dos POs registrados; a alternativa escolhida permanece pendente nas fontes documentais. | US11 ou US13; [roadmap](roadmap.md) |
| 1.4.3.4 | MVP integrado e evidência de validação | Fluxos de aprendizagem, gamificação e professora demonstráveis; versões, resultados de testes, defeitos e decisão dos POs documentados. | [#22](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/22), [roadmap](roadmap.md) |

Geração de questões acompanhadas de imagens, paciente virtual completo e entrega simultânea dos dois pilotos não integram o MVP aprovado no [Canvas documentado](lean_inception.md). A existência de trabalho técnico em IA, como [#96](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/96) e [#97](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/97), não substitui a decisão do PO sobre o piloto.

### 1.5 Dashboard Analítico do AnatoQuizUp — código proposto

Esta iniciativa aparece separadamente no print e na [#167](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/167). Trata indicadores do **projeto** em Streamlit; o painel pedagógico da professora pertence a 1.4.3.1. Os códigos `1.5.x` são propostas de numeração, pois os filhos não estão visíveis no print.

| Código | Pacote de trabalho | Entregável e critério de conclusão | Referência |
| :---: | --- | --- | --- |
| 1.5.1* | DA-R1 | Primeira visão utilizável de métricas e fontes da R1, com limites dos dados registrados. | [#168](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/168), [dashboards](../dashboards.md) |
| 1.5.2* | DA-R2 | Indicadores e análise da R2 publicados com fontes, período, cálculo e limitações explícitos. | [#169](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/169), [análise da R2](../dashboard-r2.md) |
| 1.5.3* | DA-R3 | Evolução da R3 com série histórica e indicadores de qualidade, processo, projeto e produto **quando houver dados válidos**; decisão apoiada por evidências registrada. | [#170](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/170), [#167](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/167) |

## 6. Divergências e pendências identificadas

| Tema | Evidência e encaminhamento necessário |
| --- | --- |
| Profundidade do ZenHub | O print mostra 1.1, 1.2, 1.3, MVP com R1–R3 e Dashboard, mas a maior parte dos nós está recolhida. Confrontar cada filho e a numeração `1.4`/`1.5` com Goals & Planning antes de publicar a versão definitiva. |
| Identificadores em conflito | [#134](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/134) enumera 1.2.3.1/2/3; [#151](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/151) usa 1.2.3.1 no título e 1.2.3.2 no corpo; [#152](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/152) usa 1.2.3.2 no título. Resolver sem inventar vínculo. |
| Infraestrutura duplicada | [#153](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/153) cita simultaneamente `1.2` e `1.3` como pais; [#171](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/171) é outra initiative técnica. Definir relação ou unificar escopo no ZenHub; esta EAP contabiliza as entregas em 1.3 uma vez. |
| Texto de outro projeto | [#130](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/130) e [#150](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/150) contêm descrições de outro produto. Corrigir as issues; não transportar essas especificações para o AnatoQuizUp. |
| Releases e aceite | R1 consta concluída no roadmap; [R2](../backlog/release-2.md) tem critérios pendentes, e a R3 ainda exige evidência de aceite. O print exibe R1 100%, R2 82%, R3 71%, que são progresso do plano, não validação funcional. A data de 30/11 é marco de R3, não comprovação de entrega. |
| Piloto e escopo posterior | [Roadmap](roadmap.md) e [Lean Inception](lean_inception.md) pedem escolha entre OSCE e chatbot e excluem a onda 5 do MVP; a EAP anterior descreve ambos os pilotos, paciente virtual e imagens como R3. Conciliar a decisão mais recente dos POs antes de fechar a decomposição. |
| Documentação temporal | O roadmap e o backlog local têm retratos anteriores às issues de R3, incluindo [EP07 #204](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/204). Revisar as páginas de origem em tarefa própria para evitar que uma EAP isolada simule sua atualização. |

## 7. Rastreabilidade

| Tipo | Onde verificar | Interpretação |
| --- | --- | --- |
| Grupo da EAP | Goals & Planning e issue de initiative | Ex.: `1.2` → [#131](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/131); `1.5` proposto → [#167](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/167). |
| Pacote documental/técnico | Issue numerada, arquivo ou execução | Ex.: `1.2.1.2` → [#136](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/136); `1.3.2` → [#162](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/162). |
| Pacote funcional | Release → épico → US → PR/teste/aceite | Uma US herdada ou implementada exige verificação em homologação quando o critério da release assim determina. |
| Onda da Lean Inception | [Canvas](lean_inception.md) e [roadmap](roadmap.md) | Informa prioridade; não é release nem evidência de implantação. |

Uma issue sem pacote deve ser analisada como mudança de escopo, melhoria transversal ou erro de vínculo; a correção estrutural deve atualizar o ZenHub, o diagrama e esta EAP juntos.

## 8. Política de atualização

Revisar o documento quando mudar um grupo, pacote, escopo aprovado do MVP ou distribuição entre releases. Registrar a decisão e os links das fontes; atualizar simultaneamente o visual e o histórico. Situações de sprint, responsáveis e fechamento de tarefas permanecem no ZenHub/GitHub. Antes de declarar uma release aceita, conferir versões implantadas, testes e decisão dos POs.

## 9. Referências

- [Goals & Planning do AnatoQuizUp](https://app.zenhub.com/workspaces/2026-2-anatoquizup-62c22d94edb2f3001765c363/board) — grupos superiores visíveis no print fornecido em 29/11/2026.
- [Lean Inception](lean_inception.md), [Backlog](../backlog/visao-geral.md), [R1](../backlog/release-major-1.md), [R2](../backlog/release-2.md) e [Roadmap](roadmap.md) — escopo e planejamento do AnatoQuizUp.
- [EAP AnatoQuizUp 2026.1](https://fga-eps-mds.github.io/2026-1-AnatoQuizUp-Doc/processo/eap/) — referência histórica conservada da versão anterior.

## 10. Histórico de versões

| Data | Versão | Descrição | Responsável | Revisão |
| --- | --- | --- | --- | --- |
| 27/09/2026 | 1.0 | Estrutura inicial de 2026.2 e diagramas. | Equipe AnatoQuizUp 2026.2 | [PR #45](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/pull/45) |
| 12/10/2026 | 2.0 | Cobertura do ciclo completo por fases e releases. | Letícia Torres Soares Martins | Registro da versão anterior |
| 29/11/2026 | 3.0 | Organização por grupos de entrega, rastreabilidade e divergências. | Equipe AnatoQuizUp 2026.2 | Equipe AnatoQuizUp 2026.2 (revisão no PR) |
