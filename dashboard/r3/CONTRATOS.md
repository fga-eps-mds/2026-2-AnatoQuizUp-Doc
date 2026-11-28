# Contratos do Dashboard R3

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

- Data de criação: 27/11/2026
- Responsável: Carlos e Brenno
- Status: provisório, formato validado (9 linhas, 6 colunas, sem células vazias)
- Métricas: coverage, duplicated_lines_density, complexity, security_rating, tests, test_failures, test_errors, test_execution_time, comment_lines_density (todas presentes na captura de 27/11/2026, Quiz-Service)
- Pendência: as colunas aspecto e caracteristica têm valores idênticos nesta versão. Aguarda consulta ao artigo do Q-Rapids (Fernández-Sáez et al., ICSE 2018) e validação do professor antes de ser tratado como decisão.
- Não cobertos: confiabilidade e manutenibilidade como rating (o Sonar desta captura não fornece reliability_rating nem sqale_rating); desempenho e usabilidade (sem métrica).
