# Diagrama de microsserviços

Visão de relações entre componentes, tecnologias e dispositivos de acesso do AnatoQuizUp (R3).
Fonte: [Visão geral da arquitetura](visao-geral.md), [Endpoints](endpoints.md), e `package.json` de cada repositório (versões verificadas em 27/11/2026).

## Componentes e relações

```mermaid
flowchart LR
    user(["Usuário<br/>Aluno / Professor / Admin"])
    web["Web<br/>React 19 + Vite 8<br/>(público)"]
    bff["BFF<br/>Node + Express 5<br/>(público)"]
    usr["Usuario-Service<br/>Express 5 + Prisma 6<br/>(privado)"]
    quiz["Quiz-Service<br/>Express 5 + Prisma 6<br/>(privado)"]
    chatbot["ChatbotOSCE<br/>Express<br/>(privado)"]
    gemini[("Gemini API<br/>(externa)")]
    authDb[("Auth DB<br/>PostgreSQL")]
    quizDb[("Quiz DB<br/>PostgreSQL")]
    minio[("MinIO / S3<br/>imagens de questões")]

    user --> web
    web -->|"HTTPS REST<br/>Bearer JWT"| bff
    bff -->|"/autenticacao, /usuarios,<br/>/admin, /amizade"| usr
    bff -->|"/questoes, /quiz, /turmas, /lista,<br/>/loja, /inventario, /conquistas, /ranking"| quiz
    bff -->|"/ia/dica, /ia/perguntar"| gemini
    bff -->|"/ia/osce/* (proxy)"| chatbot
    chatbot --> gemini
    usr --> authDb
    quiz --> quizDb
    quiz --> minio
```

## Regras de comunicação

- O Web acessa somente o BFF, que é o único ponto público da camada de serviços.
- O BFF valida o JWT na borda, injeta `X-Internal-Token` e headers `X-User-*`, e encaminha para o serviço responsável.
- Os bancos são separados: o Usuario-Service não acessa o banco do Quiz-Service, e o Quiz-Service não acessa a tabela de usuários.
- Identificadores como `criadoPorId` e `usuarioId` são referências externas, não chaves estrangeiras entre bancos.
- O BFF agrega dados de mais de um serviço em `/ranking/*` (Quiz + Usuário) e `/perfis/:id/social` (Usuário + Quiz).
- O ChatbotOSCE só é alcançável pelo proxy do BFF em `/ia/osce/*`, e revalida o token e exige o `x-internal-token`.

## Tecnologias verificadas

| Componente | Tecnologia (verificada) | Banco | Fonte |
|---|---|---|---|
| Web | React 19.2.4, Vite 8.0.4 | — | `package.json` |
| BFF | Express 5.1.0 | — (não possui banco) | `package.json` |
| Usuario-Service | Express 5.1.0, Prisma 6.17.1 | PostgreSQL (Auth DB) | `package.json` |
| Quiz-Service | Express 5.1.0, Prisma 6.17.1 | PostgreSQL (Quiz DB) | `package.json` |
| ChatbotOSCE | Express 5.1.0 | Nenhum. Sem persistência: o histórico da conversa é enviado pelo cliente a cada chamada (limite de 100 turnos). | `package.json`, `docker-compose.yml` e `src/routes/osce.routes.ts` |
| Gemini API | Provedor de LLM externo | — | `visao-geral.md` |
| MinIO / S3 | Armazenamento de imagens de questões | — | README do Quiz-Service |

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 27/11/2026 | 1.0 | Criação do documento de Diagrama de Microsserviços | [Carlos Eduardo](https://github.com/dudupaz) | [Brenno Silva](https://github.com/Brenno-Silva01) |
