# Plano de Qualidade — Release 3

**Estado:** proposta para revisão; não aprovada nem publicada. Rastreabilidade: [QUAL.01 #147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147), [QUAL.02 #148](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/148), [QUAL.03 #149](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/149) e [épico #146](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/146). Aplicação preliminar: [avaliação de qualidade](avaliacao-final.md).

## Objetivo, escopo e modelo

Orientar decisões sobre qualidade do produto e de sua entrega, com fontes verificáveis e limitações explícitas. O escopo das issues abrange Web, BFF, Quiz-Service, Usuario-Service e Doc; detalhes de arquitetura estão na [visão geral](../arquitetura/visao-geral.md). Dados do ChatbotOSCE existentes no projeto são suplementares e não substituem esse escopo.

Qualidade do **produto** trata de seus comportamentos e atributos; qualidade do **processo**, de testes, revisão e CI; qualidade do **projeto**, de planejamento e governança. O quadro abaixo relaciona objetivos aos nomes de características solicitados na issue, como orientação provisória baseada na ISO/IEC 25010. A edição aplicável, a nomenclatura e as subcaracterísticas devem ser conferidas na norma antes da aprovação. O [contrato de dados](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/CONTRATOS.md) informa que o mapeamento da equipe inspirado em Q-Rapids é provisório e não é a hierarquia oficial; referência, aspecto e validação pelo professor permanecem pendentes. Não calcular índice composto sem pesos e limiares aprovados.

| Objetivo | Característica candidata | Evidência ou limitação |
| --- | --- | --- |
| Atender aos fluxos | Adequação funcional | Critérios e testes integrados; cobertura não comprova aceite |
| Responder sob carga | Eficiência de desempenho | Sem medição suficiente neste recorte |
| Integrar componentes | Compatibilidade | Testes de integração, quando disponíveis |
| Permitir uso compreensível | Usabilidade | Avaliação com usuários não comprovada neste recorte |
| Manter comportamento | Confiabilidade | Testes e falhas; rating ausente em algumas capturas |
| Proteger dados e acesso | Segurança | Achados e análise de segurança; conferir origem e versão |
| Facilitar evolução | Manutenibilidade | Duplicação e complexidade; rating pode estar ausente |
| Operar em ambientes previstos | Portabilidade | Instalação e implantação devem ser verificadas |

Subcaracterísticas e exclusões requerem seleção justificada após consulta da norma; ausência de medição não significa ausência de risco.

## Catálogo e interpretação

| Medida e objetivo | Fórmula, unidade e fonte | Sentido / interpretação |
| --- | --- | --- |
| Cobertura por dimensão — identificar lacunas de teste | itens cobertos ÷ itens instrumentados × 100; % por linhas, comandos, funções ou branches; `coverage-summary.json` / capturas Jest | Maior é desejável, sujeito a exclusões e escopo. [metas.json](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/config/metas.json) registra meta R3 de 90%; dimensão e aplicação por repositório devem ser aprovadas antes de classificar conformidade. |
| Duplicação — orientar manutenção | linhas duplicadas ÷ linhas analisadas × 100; %; SonarCloud `duplicated_lines_density` | Menor geralmente é desejável; faixas não aprovadas. |
| Confiabilidade, segurança e manutenibilidade — orientar investigação | classificações e achados da captura SonarCloud, quando disponíveis | Registrar valor e definição da fonte; não atribuir faixas ou converter notas A–E sem critérios aprovados. |
| Execução de testes — detectar falhas | quantidade de testes e falhas por execução; relatórios Jest ou `sonar-report.xml` quando disponíveis | Investigar falhas e bloqueios; não usar contagem isolada como medida de qualidade. |
| Estabilidade de CI — identificar quebras | sucessos ÷ (sucessos + quebras) × 100, conforme regra registrada no [dashboard](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/README.md); GitHub Actions | Maior é desejável; separar reexecuções e tentativas iniciais indisponíveis. Faixas não aprovadas. |
| Defeitos — acompanhar correções | Contagem de problemas únicos por período, com issue e estado; GitHub | Indisponível para o recorte exigido sem fonte e classificação suficientes; PR não equivale a defeito único. |
| Produto e uso | Medidas instrumentadas com população e período definidos | Não calcular sem dados válidos; ver [métricas R2](../metricas-produto-r2.md). |

`coverage/lcov.info` pode servir de entrada de cobertura ao Sonar; `coverage/coverage-summary.json` detalha dimensões; `sonar-report.xml` descreve execução quando gerado. A existência, versão e envio de cada arquivo devem ser verificados por repositório e execução, assim como os Quality Gates. Fontes brutas históricas ficam em `analytics-raw-data/`; saídas específicas da R3, em `coletas-r3/`, segundo o contrato. Registrar repositório, branch, commit, coleta, configuração e limitações; arquivo ausente é **indisponível**, nunca zero.

## Coleta, governança e limitações

Proposta de procedimento: coletar antes do encerramento e após mudanças relevantes; identificar executor, analista, período e versão; preservar artefatos e logs; registrar falhas de coleta e mudanças de configuração; relacionar desvios a evidências e issues existentes; revisar com a equipe. Periodicidade e responsáveis nominais ainda dependem de definição. A avaliação final deve expor cada repositório, sem médias que escondam resultados críticos. Faixas de atenção e crítica, critérios de ação, tratamento formal de notas A–E e revisão periódica requerem aprovação; não há base para inventá-los.

Mudanças de exclusões, arquitetura e janelas prejudicam comparações. Teste, homologação e produção são ambientes distintos. Cobertura alta não prova correção funcional nem qualidade pedagógica; ausência de dados não é ausência de problemas. A investigação das exclusões e da integridade das coletas pertence à [#147](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/147).

## Referências e revisão

[Contratos de dados](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/blob/2c6f9a0944719982d73b824e51ba36ba253fa9a1/dashboard/r3/CONTRATOS.md) · [Dashboard R3](../dashboard-r3.md) · [Roteiro de testes](roteiro-testes.md) · [EAP](../produto/EAP.md). ISO/IEC 25010 e a referência primária de Q-Rapids precisam ser identificadas e conferidas pela equipe antes de afirmar conformidade.

Autor e revisor: pendentes de identificação; revisão independente e aprovação de critérios pendentes.

| Data | Versão | Registro | Revisão |
| --- | --- | --- | --- |
| 30/11/2026 | 0.1 | Proposta baseada em contratos e fontes existentes | [Gabriel Freitas](https://github.com/gabrielfreitass1) |
