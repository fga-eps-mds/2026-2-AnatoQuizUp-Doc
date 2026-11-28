## Quiz-Service

Legenda: seta sólida = dependência de lógica entre módulos de domínio; seta tracejada = contrato (tipo, DTO ou mapper). Módulos sem setas são consumidos pelas rotas e aparecem na lista abaixo do diagrama.

```mermaid
flowchart TB
    subgraph Núcleo de domínio
        quiz["quiz"]
        progressao["progressao"]
        missoes["missoes"]
    end

    subgraph Domínios de apoio
        questoes["questoes"]
        conquistas["conquistas"]
        loja["loja"]
    end

    quiz --> questoes
    quiz --> missoes
    quiz --> conquistas
    quiz --> loja
    progressao -->|"bloquearMissoes,<br/>contabilizarQuiz"| missoes
    missoes -.->|"creditarXp"| progressao
    progressao -.->|"RegistroQuestaoCompleta (tipo)"| questoes
    progressao -.->|"mapper"| quiz
```

**Ponto de atenção:** `progressao` e `missoes` se importam mutuamente, pelos repositórios. A ida de `progressao` para `missoes` é uma dependência de função (`bloquearMissoes`, `contabilizarQuiz`), desenhada sólida. A volta de `missoes` para `progressao` é uso de `creditarXp`, do `elo.repository`, desenhada tracejada. Como é um acoplamento bidirecional de persistência, deve ser discutido com o time, não corrigido neste documento.

**Módulos consumidos pelas rotas (sem dependências de domínio):** `inventario`, `dashboardAluno`, `dashboardTurma`, `lista`, `ranking`, `resolucaoLista`, `turma`.

**Fora do diagrama de domínio:** `database` (cliente Prisma) e `responses` (tipos compartilhados).

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 27/11/2026 | 1.0 | Criação do documento de Visão Lógica | [Carlos Eduardo](https://github.com/dudupaz) | [Leticia Martins](https://github.com/leticiatmartins) |
