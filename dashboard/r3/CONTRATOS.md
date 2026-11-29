# Contratos de dados da R3

Contratos em dashboard/config, conforme o guia da equipe.

| Arquivo | Campos |
| --- | --- |
| metas.json | releases por nome com inicio, fim, tipo, meta_cobertura e orcamento; data_corte e data_definicao |
| sequenciador.csv | etapa, item, esforco, valor, issue_vinculada |
| aceites.csv | historia, release, data_aceite, po, evidencia_link, issue |
| hipoteses.csv | hipotese, metrica, limiar, data_definicao, fonte, versao_avaliada, periodo, amostra, resultado |
| releases.csv | repo, tag, tipo, data, commit, escopo, deploy_homologacao, observacao |
| riscos.json | id, risco, categoria, probabilidade, impacto, situacao, ocorrencia, resposta, efeito e evidencia |
| pessoas.csv | squad, integrante, papel, capacidade_prevista, capacidade_realizada, periodo |
| decisoes.csv | id, data_registro, area, titulo, causa, analise, decisao, resultado, evidencia, status |
| revisao-decisoes-r2.csv | id, proposta_r2, evidencia_de_adocao, resultado_verificado, avaliacao, contabilizada_na_g1 |
| horas.csv | integrante, semana (segunda-feira, AAAA-MM-DD), horas (vazio quando não há registro) |
| evm-agil.csv | export do AgileEVM por release e sprint; não é fonte de horas |
| estimativas-horas.json | data_definicao, natureza, custo_hora e premissas por release |
| evm-escopo.json | recorte de US por release, implementadas, datas de fechamento e corte da coleta |
| qrapids.csv | metrica, medida, fator, aspecto, caracteristica, subcaracteristica |

## Historico de mudancas

| Data | Mudanca | Motivo |
| --- | --- | --- |
| 28/11/2026 | Nova coleta resumida de Actions e PRs para os cinco repositórios de código. | Corrigir a seleção indevida das capturas antigas e registrar os totais atuais sem editar os arquivos automáticos históricos. Os resumos guardam fonte, data e contagens verificadas diretamente no GitHub. |
| 28/11/2026 | Inclusão de `estimativas-horas.json`. | Registrar as premissas da reconstrução retrospectiva de R1 e R2 (7 h por integrante/semana). A R3 não usa estimativa: as horas vêm da aba Horas. Esses valores alimentam apenas estimativas de AC, CPI e CV, sinalizadas como estimativas. |
| 28/11/2026 | Datas e BACs de R1, R2 e R3 consolidados em `metas.json`. | Eliminar a divergência entre os contratos e usar a versão 2.1 do plano de custos como fonte única do EVM. |
| 28/11/2026 | Riscos RN01-RN09 atualizados com situação, ocorrência, resposta, efeito e evidência. | Diferenciar risco previsto de ocorrência confirmada e permitir análise do tratamento aplicado. |
| 28/11/2026 | `pessoas.csv` preenchido por release. A capacidade realizada é estimativa retrospectiva aproximada. | Consolidar squads e capacidade. Não houve apontamento exato de horas por integrante antes da R3. |
| 28/11/2026 | `horas.csv` regenerado a partir da aba `Horas` da planilha, com `semana` convertida para segunda-feira. O export do AgileEVM foi preservado em `evm-agil.csv`. | O guia define `horas.csv` como `integrante, semana, horas`. Os valores vêm de apontamentos informados pelos integrantes, não de estimativa. |
| 28/11/2026 | Inclusão de `decisoes.csv`. | Atender à G1 com cinco decisões rastreáveis no formato causa, análise, decisão e resultado. |
| 28/11/2026 | Inclusão de `revisao-decisoes-r2.csv`. | Revisar as três propostas da R2 sem contabilizá-las antes de comprovar adoção e resultado, conforme o guia. |
| 28/11/2026 | Acréscimo do campo `issue` em `aceites.csv`. | Permitir rastreabilidade entre a aprovação e a US planejada. |
| 28/11/2026 | Acréscimo dos campos `commit` e `observacao` em `releases.csv`. | Registrar o commit de cada tag e explicar lacunas de deploy, conforme a regra A4 do guia. |

Datas em ISO 8601. Em `horas.csv`, semana é a segunda-feira em AAAA-MM-DD, e valor vazio significa ausência de registro, não zero. A equipe considerada é de 10 integrantes, conforme a aba `Horas`. As premissas aproximadas de R1 e R2 ficam em `estimativas-horas.json`, não em `horas.csv`. Em `sequenciador.csv`, `issue_vinculada` contém URLs completas de issues do GitHub separadas por ponto e vírgula. Em `aceites.csv`, cada linha registra uma issue aprovada pelos POs, com a URL do GitHub em `issue` e a referência de aprovação em `evidencia_link`. Data e release ficam vazias quando desconhecidas.

## qrapids.csv (E3)

- Data: 28/11/2026
- Responsável: Carlos
- Status: provisório. Formato: 9 linhas, 6 colunas (`metrica`, `medida`, `fator`, `aspecto`, `caracteristica`, `subcaracteristica`), sem células vazias.
- Mudança de contrato (28/11/2026): a coluna `aspecto`, exigida pelo guia, foi restaurada. Os valores ficam como `Indisponível (aguarda validação do professor)` para não inventar o nível da hierarquia antes da validação.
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

## Métricas SonarCloud (E4)

- O painel lê a captura `fga-eps-mds-*.json` mais recente por repositório, com timestamp e commit da própria captura.
- A hierarquia `qrapids.csv` associa cada métrica à característica, subcaracterística e aspecto (provisório).
- A única meta atualmente definida para comparação é a cobertura da R3, 90% em `metas.json`.
- Para as outras métricas, meta e contribuição ficam indisponíveis até o time aprovar limiares e pesos. O painel não calcula índice composto sem essa regra.
- Capturas que não tragam uma métrica são mostradas como indisponíveis; não são tratadas como zero.

## Capturas de cobertura unitária (Jest)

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

Capturas adicionais registradas em 29/11/2026:

| Repositório | Commit da `main` | Resultado | Registro |
| --- | --- | --- | --- |
| Web | `c1ba8d5` | 139 suítes e 1.137 testes passando | `coletas-r3/jest/Web/` |
| BFF | `58ac05d` | 14 suítes e 94 testes unitários passando | `coletas-r3/jest/BFF/unitario/` |
| Usuario-Service | `5b4966d` | 58 suítes e 512 testes passando | `coletas-r3/jest/Usuario-Service/` |
| ChatbotOSCE | `4fd2977` | 5 suítes e 84 testes passando | `coletas-r3/jest/ChatbotOSCE/` |

O BFF possui captura unitária válida na `main`. A suíte completa e a integração permanecem como lacunas declaradas porque os seis testes do proxy ChatbotOSCE não passam no recorte registrado.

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
- Definições usadas pelo painel: execução = ID de run distinto, contado uma vez; reexecução = run cujo `run_attempt > 1`, informado em coluna própria; quebra e taxa usam a primeira tentativa disponível.
- Totais de IDs distintos desta janela: BFF 142, ChatbotOSCE 23, Quiz-Service 265, Usuario-Service 69, Web 440. Runs com `run_attempt > 1`: 10, 1, 7, 7 e 26, respectivamente.
- O export contém apenas o estado atual do run reexecutado e não traz a conclusão da tentativa inicial. Sem dado da primeira tentativa: 10, 1, 7, 7 e 26, respectivamente; esses IDs não são removidos da contagem de execuções e os resultados iniciais não são inferidos.
- Normalização: `web` e `Web` são o mesmo repositório; `Export de metricas` e `Export de métricas` são o mesmo workflow.

## Conferência manual de PR (E2)

- Em 28/11/2026, Web PR 42 foi conferido contra o snapshot de 27/11.
- `state=MERGED`, `mergedAt=2026-11-23T15:49:38Z` e zero revisões estavam iguais na captura e no GitHub.

## Issues de defeitos e mudanças (E1)

- A fonte exigida são issues dos quatro repositórios de código com rótulos `bug`/`enhancement` ou equivalentes, associadas a uma release.
- As capturas atuais sob `analytics-raw-data/` identificam o repositório Doc, não os quatro repositórios de código. Não são usadas como evidência para E1.
- Consulta paginada à API GitHub em 28/11/2026, filtrando PRs, retornou zero issues reais nos quatro repositórios de código. Não há captura arquivada nem issues a associar a rótulos/releases; o painel informa E1 como indisponível, sem interpretar ausência de issue como ausência de defeito.
- A classificação manual de PRs permanece apenas como análise auxiliar e não substitui a métrica de issues.

## Captura de PRs do ChatbotOSCE (28/11/2026)

- Arquivo: captura de `gh pr list` do ChatbotOSCE coletada em 28/11/2026, 19h30.
- Totais: 7 PRs, 0 abertos, 0 fechados sem merge, 7 mergeados, 7 com revisão.
- Janela: diferente da janela de 27/11 dos outros quatro repositórios. Registrada aqui para que a tabela de PRs não misture janelas sem aviso.
- Efeito: com o ChatbotOSCE, o total de PRs de código passa a 124 e com revisão a 90.

## Verificações de cálculo (29/11/2026)

- **V1 (EVM × planilha):** R3, sprint S15. Planilha salva em `docs/assets/plano-de-custos-anatoquizup.xlsx`, aba AgileEVM. Painel e planilha batem: SPI 0,97; AC R$ 9.483,69 (376,5 h × R$ 25,19); CPI 6,05. R1 e R2 não têm export de pontos, por isso não há comparação.
- **V2 (runs × API GitHub):** conferido em 29/11/2026. BFF 142, Quiz-Service 265, Usuario-Service 69, ChatbotOSCE 23 batem com a captura. Web: captura 440, API 441. A diferença é de um run criado depois da captura de 27/11; não foi forçada a igualdade.
- **V3 (PRs × leitor):** Web 52, BFF 20, Quiz-Service 35, Usuario-Service 10 batem com `ler_prs`. ChatbotOSCE: 7 PRs (captura de 28/11).
- **V4 (índice composto):** indisponível: não há pesos nem limiares aprovados pelo time. Não se calcula índice.
- **V5 (aceites × comentário de origem):** pendente; o comentário original de origem ainda não foi anexado às evidências.
