# Validação da G1 — Decisões gerenciais

Data da validação local: 28/11/2026.

## Critério do guia

A G1 exige pelo menos cinco decisões verificadas. Cada decisão deve apresentar:

- causa observada;
- análise;
- ação ou decisão adotada;
- resultado;
- evidência.

As três propostas registradas na R2 devem ser revisadas e somente podem ser contabilizadas quando adoção e resultado estiverem comprovados.

## Resultado

- [x] Cinco decisões verificadas registradas em `dashboard/config/decisoes.csv`.
- [x] Todas possuem causa, análise, decisão, resultado e evidência.
- [x] As decisões abrangem pessoas, escopo, fluxo/aceite, custo/capacidade e produto.
- [x] As três propostas da R2 foram revisadas em arquivo separado.
- [x] Nenhuma proposta parcial ou pendente da R2 foi usada para completar artificialmente a contagem.
- [x] G2 e G3 permanecem atribuídos ao Carlos.

## Revisão das propostas da R2

| Proposta | Avaliação na R3 | Contabilizada |
| --- | --- | --- |
| Distribuir entregas e limitar trabalho simultâneo | Adoção parcial; não existe série semanal de implementação capaz de comprovar o resultado. | Não |
| Registrar pontos e horas reais | A baseline foi definida, mas não houve story points nem horas exatas; foram usadas aproximações retrospectivas. | Não |
| Priorizar segurança da Web | Depende da consolidação de SonarCloud, issues e PRs no bloco de qualidade. | Não |

## Validação local

- A estrutura dos dois CSVs foi conferida.
- A página de decisões foi executada com Streamlit AppTest.
- A aplicação R3 completa foi executada com Streamlit AppTest.
- Nenhuma exceção foi encontrada.
