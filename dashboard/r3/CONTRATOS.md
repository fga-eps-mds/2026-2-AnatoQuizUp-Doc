# Contratos de dados da R3

Contratos em dashboard/config, conforme o guia da equipe.

| Arquivo | Campos |
| --- | --- |
| metas.json | releases por nome com inicio, fim, tipo, meta_cobertura e orcamento; data_corte e data_definicao |
| sequenciador.csv | etapa, item, esforco, valor, issue_vinculada |
| aceites.csv | historia, release, data_aceite, po, evidencia_link, issue |
| hipoteses.csv | hipotese, metrica, limiar, data_definicao, fonte, versao_avaliada, periodo, amostra, resultado |
| releases.csv | repo, tag, tipo, data, escopo, deploy_homologacao |
| riscos.json | id, risco, categoria, probabilidade, impacto, situacao, ocorrencia, resposta, efeito e evidencia |
| pessoas.csv | squad, integrante, papel, capacidade_prevista, capacidade_realizada, periodo |
| decisoes.csv | id, data_registro, area, titulo, causa, analise, decisao, resultado, evidencia, status |
| revisao-decisoes-r2.csv | id, proposta_r2, evidencia_de_adocao, resultado_verificado, avaliacao, contabilizada_na_g1 |
| horas.csv | integrante, semana, horas |
| evm-agil.csv | resultados acumulados do AgileEVM por release e sprint |
| estimativas-horas.json | data_definicao, natureza, custo_hora e premissas por release |
| evm-escopo.json | recorte de US por release, implementadas, datas de fechamento e corte da coleta |
| qrapids.csv | metrica, medida, fator, aspecto, caracteristica, subcaracteristica |

## Historico de mudancas

| Data | Mudanca | Motivo |
| --- | --- | --- |
| 28/11/2026 | Nova coleta resumida de Actions e PRs para os cinco repositórios de código. | Corrigir a seleção indevida das capturas antigas e registrar os totais atuais sem editar os arquivos automáticos históricos. Os resumos guardam fonte, data e contagens verificadas diretamente no GitHub. |
| 28/11/2026 | Inclusão de `estimativas-horas.json`. | Registrar as premissas da reconstrução retrospectiva. As horas aproximadas alimentam AC, CPI e CV, que são identificados no painel como estimativas, não medições exatas. |
| 28/11/2026 | Datas e BACs de R1, R2 e R3 consolidados em `metas.json`. | Eliminar a divergencia entre os contratos e usar a versao 2.1 do plano de custos como fonte unica do EVM. |
| 28/11/2026 | Riscos RN01-RN09 atualizados com situação, ocorrência, resposta, efeito e evidência. | Diferenciar risco previsto de ocorrência confirmada e permitir análise do tratamento aplicado. |
| 28/11/2026 | `pessoas.csv` e `horas.csv` preenchidos por release. | Consolidar squads e capacidade; os valores realizados são uma estimativa retrospectiva aproximada, pois não houve apontamento exato de horas. |
| 28/11/2026 | Inclusão de `decisoes.csv`. | Atender à G1 com cinco decisões rastreáveis no formato causa, análise, decisão e resultado. |
| 28/11/2026 | Inclusão de `revisao-decisoes-r2.csv`. | Revisar as três propostas da R2 sem contabilizá-las antes de comprovar adoção e resultado, conforme o guia. |
| 28/11/2026 | Acréscimo do campo `issue` em `aceites.csv`. | Permitir rastreabilidade e cruzamento automático entre a aprovação e a US planejada. |
| 28/11/2026 | Acréscimo do campo `observacao` em `releases.csv`. | Explicar lacunas ou particularidades dos registros de deploy, conforme a regra A4 do guia. |

Datas em ISO 8601. Em horas.csv, semana é a segunda-feira em AAAA-MM-DD. Os valores de horas foram reconstruídos aproximadamente: 7 h por integrante/semana na R1 e R2 e 12 h na R3; Leonardo participou somente da R1. Em sequenciador.csv, issue_vinculada contém URLs completas de issues do GitHub separadas por ponto e vírgula. Em aceites.csv, cada linha registra uma issue aprovada pelos POs, com a URL do GitHub em issue e a referência de aprovação em evidencia_link. Data e release ficam vazias quando desconhecidas.

## qrapids.csv (E3)

- Data: 27/11/2026
- Responsável: Carlos e Brenno
- Status: provisório. Formato validado: 9 linhas, 5 colunas (metrica, medida, fator, caracteristica, subcaracteristica), sem células vazias.
- Mudança de contrato (27/11/2026): a coluna `aspecto` foi removida. Motivo: no artigo consultado (Franch et al., TOOLS 2019, versão em PDF disponível ao time), não foi localizada a definição de aspecto como nível de hierarquia, e a coluna repetia a característica. A versão anterior, com 6 colunas, não é versionada.
- Fator: adaptação do time, baseada na ISO/IEC 25010. Não é a hierarquia oficial do Q-Rapids.
- Características e subcaracterísticas: ISO/IEC 25010. Conferir na norma antes de validar.
- Métricas cobertas: coverage, duplicated_lines_density, complexity, security_rating, tests, test_failures, test_errors, test_execution_time, comment_lines_density. Verificadas na captura de 27/11/2026 do Quiz-Service (`fga-eps-mds-2026_2_UNB-AnatoQuizUp-QUIZ-SERVICE-11-27-2026-12-46-00-v0.0.4.json`).
- Não cobertas (lacunas explícitas):
  - confiabilidade e manutenibilidade como rating: a captura não traz reliability_rating nem sqale_rating;
  - desempenho e usabilidade: sem métrica Sonar;
  - Q-Rapids como hierarquia oficial: pendente de referência e de validação do professor.
- Pendências:
  1. Confirmar a referência oficial do Q-Rapids com o professor (o DOI da bibliografia do plano de ensino não corresponde a um artigo do ICSE; conferir).
  2. Validar o mapeamento com o professor antes de tratá-lo como decisão.
  3. Conferir as características e subcaracterísticas na ISO/IEC 25010.

## Captura de cobertura unitária (Jest)

- Repositório: Quiz-Service
- Registro: coletas-r3/jest/Quiz-Service/jest-coverage-Quiz-Service-11-28-2026-14-17-30.json
- Commit testado: feb9996, branch main, árvore limpa
- Data da execução: 28/11/2026, 14h17 (horário de Brasília)
- Node: 24.22.3 (exigido pelo engines do package.json)
- Comando: npm run test:ci (jest --coverage --runInBand)
- Banco de testes: anatoquizup_quiz_test, recriado (DROP e CREATE), com migrate deploy, sem seed
- Resultado: 88 suítes e 960 testes passando
- Rodadas descartadas: 14 suítes com falha (banco parado) e 16 suítes com falha (banco com seed de desenvolvimento). Nenhuma delas foi usada.
- Regra de armazenamento: saídas geradas pelo R3 ficam em coletas-r3/. analytics-raw-data/ contém somente capturas brutas automáticas, lidas pelos leitores do R2 e do R3.
- Incidente de 28/11/2026: a captura de Jest e as capturas de issues de 27/11 (17h23) foram gravadas em analytics-raw-data/ e alteraram o que o R2 e os leitores exibiam. A captura de Jest e as de issues foram movidas para coletas-r3/ (issues para fora do repositório), sem apagar dados.

## Fonte de issues do Doc para velocity e EVM (R3)

- Arquivo: coletas-r3/issues-doc/GitHub_API-Issues-fga-eps-mds-2026-2-AnatoQuizUp-Doc-11-27-2026-12-46-00.json
- Data de referência: 27/11/2026, 09h46 (horário de Brasília, convertido do UTC do nome do arquivo)
- Conteúdo: 291 itens, 231 issues reais, 122 abertas e 109 fechadas
- Decisão: usar esta captura para velocity e EVM do R3, por ser a mais atual até a data de corte
- Efeito conhecido: a velocity do R3 (7,6 issues/sprint) não é comparável à do R2 (6,7), que usou a captura de 26/10
- Regra: o R2 continua lendo a cópia em analytics-raw-data/Quiz-Service/; o R3 lê somente de coletas-r3/

## Capturas de CI/CD (Runs do GitHub Actions)

- Arquivos: analytics-raw-data/<repo>/GitHub_API-Runs-fga-eps-mds-2026-2-AnatoQuizUp-<repo>-11-27-2026-16-*.json
- Janela de coleta: 27/11/2026, entre 16h38 e 16h40 (horário de Brasília), cinco repositórios.
- Formato: objeto com a chave `workflow_runs`, gerado por `gh api .../actions/runs --paginate` com `jq -s`.
- Definições usadas pelo painel: execução = run distinto, primeira tentativa; quebra = conclusão failure; reexecução = run_attempt > 1 (coluna própria); taxa = sucessos ÷ (sucessos + quebras).
- Totais de primeira tentativa desta janela: BFF 132, ChatbotOSCE 22, Quiz-Service 258, Usuario-Service 62, web 414.
- Atenção: o arquivo tem mais linhas que execuções. Total de linhas (BFF 142, ChatbotOSCE 23, Quiz-Service 265, Usuario-Service 69, web 440) inclui reexecuções (run_attempt > 1). O painel mostra só a primeira tentativa (132, 22, 258, 62, 414).
- Normalização: `web` e `Web` são o mesmo repositório; `Export de metricas` e `Export de métricas` são o mesmo workflow.
