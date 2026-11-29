# Visão de Dados — DER e MER

## Escopo e fontes

O AnatoQuizUp mantém dois bancos PostgreSQL independentes, cada um sob responsabilidade de um serviço e modelado com Prisma:

| Banco | Serviço | Fonte do diagrama |
|---|---|---|
| Auth DB | Usuario-Service | `2026-2-AnatoQuizUp-Usuario-Service/prisma/schema.prisma` |
| Quiz DB | Quiz-Service | `2026-2-AnatoQuizUp-Quiz-Service/prisma/schema.prisma` |

O **DER** abaixo é uma visão física derivada dos modelos Prisma: mostra entidades, atributos, tipos de campo representados no diagrama, chaves primárias e estrangeiras, restrições únicas e relações declaradas no schema. Não se trata de um dump de DDL PostgreSQL.

O **MER** é conceitual: privilegia entidades e relações do domínio, removendo chaves técnicas e tabelas de junção puramente estruturais. Os dois bancos permanecem separados também nesta visão. `Usuario` no Quiz DB é uma referência externa identificada por `usuarioId`, `alunoId` ou `professorId`; não há chave estrangeira entre os bancos.

## DER — bancos físicos

### Quiz DB — Quiz-Service

![DER do Quiz-Service: modelos, chaves e relações](../assets/images/arquitetura/der-quiz-service.svg)

O diagrama [`der-quiz-service.svg`](../assets/images/arquitetura/der-quiz-service.svg) inclui todos os modelos do schema, inclusive os de gamificação, missões e casos OSCE. `usuarioId`, `alunoId`, `professorId`, `criadoPorId` e outros identificadores sem relação Prisma são referências externas, não FKs do Quiz DB. `TentativaQuiz.questaoIds` é uma lista de IDs serializada, não uma relação declarada no Prisma.

### Auth DB — Usuario-Service

![DER do Usuario-Service: modelos, chaves e relações](../assets/images/arquitetura/der-usuario-service.svg)

`Exemplo` está no schema e aparece no DER ([`der-usuario-service.svg`](../assets/images/arquitetura/der-usuario-service.svg)), mas é um modelo de exemplo, sem ligação com o domínio funcional. `Usuario.aprovadoPorId` não possui relação Prisma declarada. As duas referências de `Amizade` a `Usuario` são papéis distintos (`usuarioOrigemId` e `usuarioDestinoId`).

## MER — domínio conceitual

![MER conceitual do AnatoQuizUp](../assets/images/arquitetura/mer-conceitual.svg)

No Auth DB, a pessoa usuária estabelece amizades direcionais; tokens de sessão e redefinição são detalhes técnicos e não aparecem no MER. No Quiz DB, as relações entre usuário e dados de quiz/gamificação usam identificadores externos: elas representam associação conceitual, não integridade referencial entre bancos.

O schema do Quiz-Service persiste `CasoOsce` e `ExameCasoOsce`; não contém entidades de sessão da conversa nem rubricas de avaliação. A rubrica descrita na funcionalidade OSCE é mantida na aplicação, fora destes modelos persistidos.

## Regras de leitura

- `PK` indica chave primária; `FK` indica chave estrangeira declarada com `@relation` no mesmo banco; `UQ` indica campo único.
- As setas do DER partem da entidade que contém a FK para a entidade referenciada. Uma FK única indica relação 1:1; as demais indicam N:1. Campos opcionais permitem ausência da entidade referenciada.
- Os tipos de campo e nomes de enumeração exibidos são derivados dos schemas Prisma. Índices, valores dos enums e detalhes específicos do PostgreSQL devem ser consultados nos schemas de origem.
- Relações entre bancos não são desenhadas como FKs. A consistência desses IDs externos depende da aplicação e dos contratos entre serviços.
- Os diagramas foram gerados a partir dos schemas Prisma dos repositórios vizinhos. Ao alterar modelos ou relações, atualize os DERs e revise o MER.

## Referências

- [Banco de Dados](banco-de-dados.md) — visão resumida dos bancos, domínios e armazenamento.
- [Visão Geral da Arquitetura](visao-geral.md) — serviços e comunicação entre componentes.
- [Chatbot de Simulação OSCE](chatbot-osce.md) — escopo funcional da simulação.

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 28/11/2026 | 1.0 | Criação da Visão de Dados — DER e MER | [Carlos Eduardo](https://github.com/dudupaz) | [Letícia Martins](https://github.com/leticiatmartins) |
