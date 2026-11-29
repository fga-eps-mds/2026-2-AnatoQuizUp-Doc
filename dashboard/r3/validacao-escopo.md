# Validação dos blocos B2 e B4

Data da validação local: 28/11/2026.

## Estados apresentados separadamente

| Indicador | Resultado |
| --- | ---: |
| US funcionais planejadas na R3 | 13 |
| US aprovadas para desenvolvimento | 13/13 (100%) |
| US implementadas | 13/13 (100%) |
| Aceite final da implementação | Em aberto |

Aprovação para desenvolvimento não é tratada como aceite final. As US permanecem em aberto até a validação final dos POs.

## US39

A US39 corresponde à issue [#281](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/issues/281). Brenno confirmou que Hugo aprovou a história no Discord em 16/11/2026. O contrato aponta para o canal de validação do projeto.

## Hipóteses do Canvas

As oito hipóteses estão presentes. Quatro possuem cálculo completo em amostra controlada, duas possuem resultado parcial e duas permanecem indisponíveis. Nenhuma é apresentada como validada com usuários reais, pois os limiares ainda são propostas e não existe base de uso real suficiente.

## Testes locais

- [x] As 13 issues do baseline funcional aparecem na tabela.
- [x] As 13 possuem aprovação para desenvolvimento.
- [x] As 13 aparecem como implementadas.
- [x] O aceite final aparece como “Em aberto”.
- [x] A US39 aparece vinculada à issue #281.
- [x] As oito hipóteses aparecem com o estado correto: quatro “Amostra controlada”, duas “Parcial” e duas “Indisponível”.
- [x] O painel de escopo executa sem exceções no Streamlit AppTest.
