# Dashboard Analítico da R3

O Dashboard Analítico da Release 3 reúne os principais indicadores da etapa final do AnatoQuizUp. Ele consolida dados de planejamento, execução, qualidade, CI/CD, custos, riscos e aceite do produto, permitindo acompanhar a R3 sem consultar separadamente todos os repositórios e arquivos de evidência.

[Acessar o Dashboard R3 no Streamlit](https://2026-2-anatoquizup-dashboard-r3.streamlit.app/){ .md-button .md-button--primary }

!!! info "Visualização completa"
    Esta página apresenta somente um resumo. Os valores, gráficos, tabelas, fontes e limitações de cada indicador estão disponíveis no dashboard interativo.

## Objetivo

O painel foi desenvolvido para apoiar a verificação da entrega final e responder, de maneira integrada, às seguintes questões:

- como evoluíram o escopo, o valor agregado e o custo aproximado das releases;
- qual foi o comportamento dos pipelines de CI/CD e dos pull requests;
- quais versões e evidências de implantação foram identificadas;
- como estão cobertura, duplicação, segurança e testes dos serviços;
- quais riscos, decisões gerenciais e limitações precisam ser considerados;
- quais resultados possuem evidência verificável e quais permanecem indisponíveis.

## Resumo dos resultados

| Indicador | Síntese da R3 |
| --- | --- |
| **Escopo funcional** | 13 de 13 histórias planejadas foram implementadas. O aceite é tratado separadamente conforme a evidência disponível. |
| **Qualidade de código** | As capturas mais recentes dos cinco repositórios analisados apresentam cobertura entre 92,6% e 99,1%, acima da meta de 90% da R3. |
| **EVM** | Valor planejado de R$ 19.113,96 e valor agregado de R$ 19.676,14 para o recorte da release. |
| **Custo aproximado** | R$ 9.483,69, calculado retrospectivamente a partir do esforço estimado; não representa apontamento exato de horas. |
| **Indicadores de produto** | Os cálculos disponíveis usam amostra controlada e verificam as fórmulas, mas não comprovam comportamento de usuários reais. |

## Conteúdo do dashboard

| Área | Informações apresentadas |
| --- | --- |
| **Pipelines de CI/CD** | Execuções, sucessos, falhas, taxas e situação dos workflows por repositório. |
| **Pull requests** | PRs identificados, revisados e integrados no período analisado. |
| **Releases e implantação** | Releases major, versões técnicas, commits e evidências de deploy. |
| **Defeitos e mudanças** | Registros encontrados nas fontes disponíveis e limitações da classificação. |
| **Qualidade do produto** | Cobertura, duplicação, complexidade, segurança e resultados dos testes. |
| **EVM e custos** | Valor planejado, valor agregado e custo aproximado de R1, R2 e R3. |
| **Riscos e capacidade** | Situação dos riscos, composição da equipe, capacidade e cadência. |
| **Decisões gerenciais** | Decisões tomadas a partir das evidências e seus resultados observados. |
| **Canvas Analytics** | Síntese dos indicadores de produto, processo, qualidade e entrega. |

## Como interpretar

Os indicadores foram construídos a partir de dados versionados no repositório, capturas do SonarCloud, registros de testes, GitHub Actions, pull requests, documentos do projeto e evidências de aceite disponíveis.

Para evitar conclusões incorretas, o painel adota os seguintes critérios:

- **indisponível não significa zero**: indica ausência de dado ou evidência suficiente, acompanhada do respectivo motivo;
- **implementação e aceite são eventos diferentes** e são apresentados separadamente;
- **custos são aproximações retrospectivas**, pois não houve apontamento semanal exato de horas pela equipe;
- **resultados de amostra controlada não representam uso real** da aplicação;
- métricas sem meta aprovada são exibidas como diagnóstico, sem classificação artificial de sucesso ou falha.

## Escopo da análise

O dashboard utiliza informações dos repositórios Web, BFF, Quiz-Service, Usuario-Service, ChatbotOSCE e do repositório de documentação. O recorte da R3 considera as histórias funcionais planejadas para a entrega, sem inflar o total com tarefas exclusivamente documentais.

As fontes técnicas e arquivos de configuração utilizados pelo painel estão versionados nas pastas `analytics-raw-data/`, `coletas-r3/`, `dashboard/config/` e `dashboard/r3/`.

## Acesso

O dashboard pode ser acessado diretamente pelo link abaixo. A aplicação está publicada no Streamlit Community Cloud e pode levar alguns instantes para iniciar após um período sem uso.

[Abrir o dashboard completo](https://2026-2-anatoquizup-dashboard-r3.streamlit.app/){ .md-button .md-button--primary }

[Consultar o repositório de documentação](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc){ .md-button }

## Histórico de versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 29/11/2026 | 1.0 | Criação da página resumida e disponibilização do Dashboard Analítico R3 | [Brenno da Silva Oliveira](https://github.com/brenno-silva01) | [Carlos Eduardo Paz](https://github.com/dudupaz) |
