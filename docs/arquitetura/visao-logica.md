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

## Usuario-Service

Legenda: seta sólida = dependência de execução entre módulos (instância ou chamada); seta tracejada = contrato (tipo). Sub-módulos de `auth` aparecem dentro do grupo.

```mermaid
flowchart TB
    subgraph Autenticação
        sessao["auth / sessao"]
        aluno["auth / aluno"]
        professor["auth / professor"]
        recuperar["auth / recuperar-senha"]
    end

    subgraph Gestão de usuários
        usuarios["usuarios"]
        amizade["amizade"]
        admin["admin"]
    end

    amizade -->|"UsuariosRepository (instância em routes)"| usuarios
    amizade -.->|"UsuariosRepository (tipo no service)"| usuarios
```

**Ponto de atenção:** `admin` acessa o banco diretamente pelo próprio repositório, sem reutilizar o módulo `usuarios`. Há duplicação de consultas de usuário entre `admin` e `usuarios`. Não é erro de build, mas é um ponto de design a discutir.

**Fora do diagrama de domínio:** `exemplo` é módulo de template, sem uso em rotas de produção.

## BFF

Legenda: seta sólida = proxy (repasse direto da requisição); seta tracejada = agregação (consulta a mais de um serviço para compor uma única resposta). A camada de borda (autenticação e proxy) é usada pelas rotas, e não aparece como dependência de domínio.

```mermaid
flowchart TB
    subgraph Borda
        auth["middleware autenticação"]
        proxy["middleware proxy"]
    end

    subgraph Agregações
        ranking["ranking"]
        perfilSocial["perfil-social"]
    end

    subgraph Proxies por domínio
        pQuiz["rotas de quiz, questões,<br/>turmas, listas, loja, conquistas"]
        pUsuario["rotas de auth, usuários,<br/>admin, amizade"]
        pIA["rotas /ia"]
    end

    ranking -.->|"consulta pontuação"| quizSrv["Quiz-Service"]
    ranking -.->|"consulta nome e avatar"| usrSrv["Usuario-Service"]
    perfilSocial -.->|"consulta perfil"| usrSrv
    perfilSocial -.->|"consulta conquistas e avatar"| quizSrv

    pQuiz --> quizSrv
    pUsuario --> usrSrv
    pIA -->|"/ia/osce/*"| osce["ChatbotOSCE"]
    pIA -->|"/ia/dica, /ia/perguntar"| gemini["Gemini API"]

    auth --> proxy
    proxy --> pQuiz
    proxy --> pUsuario
    proxy --> pIA
```

**Nota de nomenclatura:** o cliente `backend` no código do BFF (`backendClient`) aponta para `BACKEND_URL`, que tem o valor padrão da porta do Usuario-Service (3333). O nome é histórico; no diagrama, o destino é o Usuario-Service.

**Ponto de atenção:** as rotas `/ranking/*` e `/perfis/:id/social` são as únicas que compõem dados de dois serviços. Todas as demais são proxies de um único destino. Por isso são as únicas representadas como agregação.

## ChatbotOSCE

Legenda: seta sólida = dependência de execução entre módulos internos; seta tracejada = dependência externa (serviço ou API). Utilidades e configuração compartilhadas aparecem agrupadas.

```mermaid
flowchart TB
    subgraph Rotas
        osce["osce.routes<br/>GET /cenarios, POST /:id/mensagem,<br/>POST /:id/finalizar, POST /melhorar-texto"]
    end

    subgraph Núcleo de simulação
        simulacao["utils / simulacao-paciente"]
        pontuacao["utils / pontuacao-osce"]
        cenarios["constants / cenarios-osce"]
    end

    subgraph Compartilhado
        middlewares["middlewares<br/>autenticação, token interno,<br/>tratamento de erros"]
        erros["errors"]
        config["config<br/>env, logger, CORS"]
    end

    osce --> simulacao
    osce --> pontuacao
    osce --> cenarios
    osce --> middlewares
    osce --> erros
    osce --> config
    osce -.->|"chamada à Gemini"| gemini["Gemini API"]
```

**Ponto de atenção:** o serviço não depende de nenhum outro serviço do sistema. Só é alcançado pelo BFF (proxy em `/ia/osce/*`), e a única dependência externa é a Gemini.

**Estado:** o serviço não persiste dados. O histórico da conversa é enviado pelo cliente a cada chamada, e a avaliação final (`/finalizar`) não grava resultado.

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 27/11/2026 | 1.0 | Criação da visão lógica do Quiz-Service, Usuario-Service,  BFF e ChatbotOSCE| [Carlos Eduardo](https://github.com/dudupaz) | [Letícia Martins](https://github.com/leticiatmartins) | 
