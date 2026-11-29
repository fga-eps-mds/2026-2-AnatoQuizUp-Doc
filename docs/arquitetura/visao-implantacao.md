# Visão de Implantação e Gerência de Configuração

## Ambientes e fluxo de publicação

O diagrama distingue a execução local em Docker, os checks de CI e a homologação. O deploy automático documentado parte de um `push` aprovado na `main`; uma execução manual do workflow também é permitida, mas o CD valida que o alvo seja a `main`. PRs executam CI quando seu destino é `main` ou `develop`.

```mermaid
flowchart LR
    subgraph Dev["Desenvolvimento local"]
        dev["feature/*, release/*, hotfix/*"]
        e2e["Compose E2E<br/>Web + BFF + Usuario-Service + Quiz-Service"]
        userdb[("PostgreSQL local<br/>Usuario-Service")]
        quizdb[("PostgreSQL local<br/>Quiz-Service")]
        minio[("MinIO local")]
        chatbot["Compose separado<br/>ChatbotOSCE"]
        dev --> e2e
        e2e --> userdb
        e2e --> quizdb
        e2e --> minio
        dev --> chatbot
    end

    subgraph Git["GitHub — repositórios por serviço"]
        pr["PR para main ou develop"]
        branches["main / develop"]
        tag["Release publicada<br/>tag vMAJOR.MINOR.PATCH"]
        release["Release GitHub<br/>ZIP código/testes"]
        ci["CI: lint, build, testes,<br/>cobertura e SonarCloud"]
        cdweb["CD Web<br/>main / dispatch manual"]
        cdapi["CD serviços<br/>main / dispatch manual"]
        pr --> ci
        branches --> ci
        tag --> release
    end

    subgraph Homol["Homologação"]
        netlify["Netlify<br/>Web"]
        railway["Railway<br/>BFF + Usuario-Service + Quiz-Service"]
        authdb[("PostgreSQL<br/>Usuario-Service")]
        qdb[("PostgreSQL<br/>Quiz-Service")]
        browser["Navegador"]
        browser --> netlify --> railway
        railway --> authdb
        railway --> qdb
    end

    dev --> pr
    ci -->|"CI aprovada na main"| cdweb --> netlify
    ci -->|"CI aprovada na main"| cdapi --> railway
```

> **Limite da evidência:** a documentação de homologação e os workflows de CD cobrem Web, BFF, Usuario-Service e Quiz-Service. O ChatbotOSCE tem CI e Compose local, mas não foi encontrado workflow de CD nem evidência de implantação em homologação; por isso não é representado como serviço publicado. O ambiente documentado também não inclui MinIO ativo em homologação.

## Mapeamento de branches, tags e ações

| Referência | Origem/destino conforme política | CI observada | CD / efeito |
|---|---|---|---|
| `main` | Branch estável; recebe PR de `release/*` e `hotfix/*` | CI em `push` e PR | Após CI aprovada, CD de homologação para Web (Netlify) e BFF, Usuario-Service e Quiz-Service (Railway). Também aceita dispatch manual apontado para `main`; os workflows conferem CI aprovada e commit atual antes de publicar. |
| `develop` | Integração do desenvolvimento; recebe PR de `feature/*` e `release/*` | CI em `push` e PR | Não há CD de homologação configurado para esta branch. |
| `feature/*` | Criada a partir de `develop`; PR de volta para `develop` | CI quando o PR tem destino `develop`; o workflow não declara `push` para feature branches | Sem publicação automática. |
| `release/*` | Criada a partir de `develop`; PR para `main` e sincronização com `develop` | CI nos PRs destinados a `main`/`develop` | A publicação em homologação ocorre depois da integração e CI na `main`, não pelo nome da branch. |
| `hotfix/*` | Criada a partir de `main`; integração em `main` e sincronização com `develop` | CI nos PRs destinados a `main`/`develop` | A publicação em homologação ocorre depois da integração e CI na `main`. |
| `vMAJOR.MINOR.PATCH` | Tag SemVer associada a uma GitHub Release publicada | Não é gatilho dos workflows de CI listados | Web, BFF, Quiz-Service e Usuario-Service anexaram workflows de release que validam SemVer e anexam ZIP de código/testes; isso não implanta o artefato. Não foi encontrado workflow de release do ChatbotOSCE. |

Os workflows de CI também incluem checks de métricas e segurança nos repositórios aplicáveis. A tabela resume os gatilhos que afetam o fluxo de integração e publicação; detalhes de cada job permanecem nos arquivos `.github/workflows/` dos repositórios.

## Containers e configuração

| Contexto | Componentes e configuração |
|---|---|
| Desenvolvimento | O Compose E2E do Web orquestra Web, BFF, Usuario-Service, Quiz-Service, dois PostgreSQL e MinIO. ChatbotOSCE tem um Compose separado; os repositórios dos serviços também definem Compose próprio para suas dependências locais. |
| Homologação | Web no Netlify; BFF e serviços de usuário e quiz no Railway; um PostgreSQL por serviço. O Web usa `VITE_API_URL` no build; as URLs internas e credenciais são configuração protegida da plataforma. |
| Configuração de ambiente | O Web mantém modelos `.env.e2e.*` em `docker/envs` para testes E2E; eles não são os valores secretos nem a fonte de configuração da homologação. |

Não publique valores de `.env`, URLs com credenciais, tokens ou segredos. A descrição operacional e os nomes das variáveis de homologação estão em [Ambiente de Homologação](../operacao/ambiente-homologacao.md).

## Fontes

- [Política de Branches](../contribuicao/branches.md).
- [Ambiente de Homologação](../operacao/ambiente-homologacao.md).
- Workflows `.github/workflows/ci.yml`, `cd.yml` e `release.yml` dos repositórios Web, BFF, Quiz-Service e Usuario-Service; CI do ChatbotOSCE.
- Arquivos `docker-compose.yml` dos repositórios Web, BFF, Quiz-Service, Usuario-Service e ChatbotOSCE, além de `Web/docker/docker-compose.e2e.yml`.

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 28/11/2026 | 1.0 | Criação da Visão de Implantação e Gerência de Configuração | [Carlos Eduardo](https://github.com/dudupaz) | [Letícia Martins](https://github.com/leticiatmartins) | 
