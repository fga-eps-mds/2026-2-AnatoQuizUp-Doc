# Visão de processos

Sequência dos fluxos principais do AnatoQuizUp, a partir das rotas e dos métodos verificados no código.
Fonte: [Endpoints](endpoints.md) e código de `loja`, `quiz` e `ia` dos serviços.

## Compra de item na loja

Validação do item, gravação no inventário, débito de moedas e registro da transação ocorrem numa única transação de banco.

```mermaid
sequenceDiagram
    participant W as Web
    participant B as BFF
    participant Q as Quiz-Service
    participant DB as Quiz DB

    W->>B: POST /api/v1/loja/comprar (Bearer JWT)
    B->>B: valida JWT
    B->>Q: POST /loja/comprar (proxy, cabeçalhos internos)
    Q->>DB: transação: valida item, grava inventário,<br/>debita moedas, registra transação
    DB-->>Q: OK ou erro
    Q-->>B: 200 compra, ou erro de validação ou saldo
    B-->>W: mesma resposta
```

## Responder quiz e ganhar XP e moedas

```mermaid
sequenceDiagram
    participant W as Web
    participant B as BFF
    participant Q as Quiz-Service
    participant DB as Quiz DB

    W->>B: POST /api/v1/quiz/responder (Bearer JWT)
    B->>Q: POST /quiz/responder (proxy, cabeçalhos internos)
    Q->>DB: registra resposta e calcula acerto
    Q->>DB: credita XP e moedas, atualiza missões
    Q-->>B: resultado da questão
    B-->>W: resultado da questão
```

## Geração de caso OSCE

```mermaid
sequenceDiagram
    participant W as Web
    participant B as BFF
    participant O as ChatbotOSCE
    participant G as Gemini API

    W->>B: POST /api/v1/ia/osce/:id/mensagem (Bearer JWT)
    B->>O: POST /osce/:id/mensagem (proxy, cabeçalhos internos)
    O->>G: contexto do caso e histórico da conversa
    G-->>O: fala do paciente
    O-->>B: resposta e turnos
    B-->>W: resposta e turnos
```

## Concessão de permissão

```mermaid
sequenceDiagram
    participant W as Web
    participant B as BFF
    participant U as Usuario-Service
    participant DB as Auth DB

    W->>B: PATCH /api/v1/admin/usuarios/:id/status (Bearer JWT)
    B->>U: PATCH /admin/usuarios/:id/status (proxy, cabeçalhos internos)
    U->>DB: atualiza status do usuário
    DB-->>U: OK
    U-->>B: resposta
    B-->>W: resposta
```

Histórico de versão no fim, no mesmo padrão de `visao-logica.md`, com autor e revisor reais.

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 27/11/2026 | 1.0 | Criação da visão de processos| [Carlos Eduardo](https://github.com/dudupaz) | [Letícia Martins](https://github.com/leticiatmartins) | 
