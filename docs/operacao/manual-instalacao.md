# Manual de instalação do AnatoQuizUp

## Finalidade

Este manual explica como instalar e executar o AnatoQuizUp completo em um computador, do zero até o sistema aberto no navegador. Ele é voltado para quem vai avaliar, demonstrar ou manter o produto e reúne, em um só lugar, as instruções que estão espalhadas nos READMEs de cada repositório.

> **Só quer usar o sistema?** Não é preciso instalar nada. A versão de homologação está disponível em <https://anatoquizup-homolog-2026-2.netlify.app>. Veja a página [Ambiente de Homologação](ambiente-homologacao.md).

## Visão geral do que será instalado

O AnatoQuizUp é composto por cinco serviços, cada um em um repositório próprio. O navegador fala apenas com a aplicação Web, que chama o BFF; o BFF repassa cada pedido ao serviço responsável.

| Ordem | Serviço | Repositório | Porta | Depende de |
| --- | --- | --- | --- | --- |
| 1 | Usuario-Service (contas, login, perfis) | [2026-2-AnatoQuizUp-Usuario-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service) | 3333 | PostgreSQL na porta 5432 |
| 2 | Quiz-Service (questões, quizzes, turmas, loja, casos OSCE) | [2026-2-AnatoQuizUp-Quiz-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service) | 3334 | PostgreSQL na porta 5433 e MinIO nas portas 9000 e 9001 |
| 3 | ChatbotOSCE (simulação de casos clínicos com IA) | [2026-2-AnatoQuizUp-ChatbotOSCE](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-ChatbotOSCE) | 3335 | Chave da Gemini API (opcional) |
| 4 | BFF (porta de entrada da API) | [2026-2-AnatoQuizUp-BFF](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF) | 4000 | Os três serviços acima |
| 5 | Web (interface para alunos, professores e administradores) | [2026-2-AnatoQuizUp-Web](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web) | 5173 | BFF |

A ordem importa: cada serviço deve estar no ar antes dos que dependem dele.

## 1. Pré-requisitos

| Ferramenta | Versão | Para quê |
| --- | --- | --- |
| [Git](https://git-scm.com/downloads) | qualquer versão recente | Baixar os repositórios. |
| [Node.js](https://nodejs.org/) | **24** (todos os repositórios têm `.nvmrc` com essa versão) | Executar os serviços. Com o [nvm](https://github.com/nvm-sh/nvm), basta rodar `nvm use` dentro de cada pasta. |
| npm | o que acompanha o Node 24 | Instalar as dependências. |
| [Docker](https://docs.docker.com/get-docker/) e Docker Compose | Docker 24 ou superior | Subir os bancos PostgreSQL e o MinIO. |
| OpenSSL | qualquer versão | Gerar os segredos compartilhados (opcional; qualquer texto aleatório longo serve). |
| Chave da [Gemini API](https://aistudio.google.com/apikey) | — | **Opcional.** Sem ela, o sistema funciona, mas a simulação OSCE e o chat de ajuda ficam desativados. |

As portas 3333, 3334, 3335, 4000, 5173, 5432, 5433, 9000 e 9001 precisam estar livres.

## 2. Baixar os repositórios

Crie uma pasta para o projeto e clone os cinco repositórios de código dentro dela:

```bash
mkdir anatoquizup && cd anatoquizup

git clone https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service.git
git clone https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service.git
git clone https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-ChatbotOSCE.git
git clone https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF.git
git clone https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web.git
```

Os comandos dos passos seguintes partem da pasta onde `anatoquizup` foi criada. Cada serviço roda no seu próprio terminal: abra um terminal novo para cada um.

## 3. Gerar os segredos compartilhados

Os serviços confiam uns nos outros por meio de dois segredos, que precisam ter **o mesmo valor** em todos os arquivos `.env` onde aparecem:

| Segredo | Para que serve | Onde aparece |
| --- | --- | --- |
| `JWT_SECRET_KEY` | Assinar e validar o login dos usuários. | Usuario-Service, Quiz-Service, ChatbotOSCE e BFF |
| `INTERNAL_TOKEN` | Garantir que os serviços só aceitem chamadas vindas do BFF. | Usuario-Service, Quiz-Service, ChatbotOSCE e BFF |

Gere um valor para cada um e guarde-os para os próximos passos:

```bash
openssl rand -hex 32   # use como JWT_SECRET_KEY
openssl rand -hex 32   # use como INTERNAL_TOKEN
```

O Usuario-Service usa ainda `JWT_REFRESH_SECRET_KEY` e `JWT_PASSWORD_REDEFINITION_SECRET_KEY`, que só existem nele. Gere um valor diferente para cada um.

> Os arquivos `.env` ficam apenas no seu computador: todos os repositórios já os ignoram no Git. Nunca publique segredos ou chaves de API em commits.

## 4. Usuario-Service

```bash
cd anatoquizup/2026-2-AnatoQuizUp-Usuario-Service
cp .env.example .env
```

Preencha o `.env`:

| Variável | Valor para instalação local |
| --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Usuário, senha e nome do banco que o Docker vai criar (por exemplo, `postgres`, uma senha à sua escolha e `postgres`). |
| `DATABASE_URL` | `postgresql://<usuario>:<senha>@localhost:5432/<banco>?schema=public`, com os mesmos valores da linha acima. |
| `JWT_SECRET_KEY`, `INTERNAL_TOKEN` | Os segredos compartilhados do passo 3. |
| `JWT_REFRESH_SECRET_KEY`, `JWT_PASSWORD_REDEFINITION_SECRET_KEY` | Segredos próprios deste serviço. |
| `BREVO_API_KEY`, `EMAIL_FROM`, `FRONTEND_PROD_URL` | Obrigatórias para o serviço iniciar. Localmente, podem receber valores de exemplo (por exemplo, `dev-sem-email`, `noreply@anatoquizup.local` e `http://localhost:5173`); só os e-mails de recuperação de senha deixam de ser enviados. |
| `CORS_ORIGINS` | `http://localhost:5173,http://localhost:4000` |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `PROFESSOR_EMAIL`, `PROFESSOR_PASSWORD` | Opcionais. Definem o e-mail e a senha das contas de administrador e de professor criadas pelo seed. Sem elas, valem os valores padrão de `prisma/seed.ts`. Também podem ser passadas direto no comando, por exemplo: `ADMIN_EMAIL=admin@exemplo.com ADMIN_PASSWORD=<senha> npm run prisma:seed`. |

Suba o banco, instale as dependências e prepare as tabelas:

```bash
docker compose up -d db
npm ci
npm run prisma:generate
npm run prisma:migrate     # cria as tabelas
npm run prisma:seed        # cria as contas de administrador e de professor e dados de demonstração
npm run dev                # inicia em http://localhost:3333
```

Deixe este terminal aberto e use um novo terminal para cada serviço seguinte.

> As contas criadas pelo seed usam os valores de `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `PROFESSOR_EMAIL` e `PROFESSOR_PASSWORD`, se estiverem definidos; caso contrário, os valores padrão de `prisma/seed.ts`. Em uma instalação que ficará acessível a outras pessoas, defina essas variáveis antes de rodar o seed ou troque as senhas logo após o primeiro acesso.

## 5. Quiz-Service

```bash
cd anatoquizup/2026-2-AnatoQuizUp-Quiz-Service
cp .env.example .env
```

Preencha o `.env`:

| Variável | Valor para instalação local |
| --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, `DATABASE_URL` | Já vêm preenchidas no `.env.example` para o banco local na porta **5433**. Se trocar a senha, altere também a `DATABASE_URL`. |
| `JWT_SECRET_KEY`, `INTERNAL_TOKEN` | Os mesmos valores do passo 3. |
| `CORS_ORIGINS` | `http://localhost:5173,http://localhost:4000` |
| `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD` | Usuário e senha do armazenamento de imagens (a senha precisa ter pelo menos 8 caracteres). |
| `MINIO_ENDPOINT` | `http://localhost` |
| `STORAGE_ENABLED` | Mantenha `true`. Use `false` só se não for usar imagens nas questões. |

```bash
docker compose up -d               # sobe o PostgreSQL (5433) e o MinIO (9000/9001)
npm ci
npm run prisma:generate
npm run prisma:migrate             # cria as tabelas
npm run prisma:seed:catalogo       # cadastra os itens da loja
npm run dev                        # inicia em http://localhost:3334
```

O Quiz-Service também tem um seed de demonstração, que cria temas, questões, turmas e listas para um professor e um aluno já cadastrados. Ele apaga os dados do Quiz-Service antes de recriá-los e só deve ser usado em ambiente de demonstração; as instruções estão na seção "Seed de homologacao" do README do Quiz-Service.

## 6. ChatbotOSCE

```bash
cd anatoquizup/2026-2-AnatoQuizUp-ChatbotOSCE
cp .env.example .env
```

Preencha o `.env`:

| Variável | Valor para instalação local |
| --- | --- |
| `GEMINI_API_KEY` | Sua chave da Gemini API. **Vazia, a simulação OSCE fica desligada** e a tela informa que o serviço de IA não está habilitado. |
| `GEMINI_MODEL` | Mantenha o padrão do `.env.example`. |
| `GEMINI_BASE_URL` | Mantenha o padrão (`https://generativelanguage.googleapis.com`). Só muda nos testes automatizados. |
| `JWT_SECRET_KEY`, `INTERNAL_TOKEN` | Os mesmos valores do passo 3. |
| `CORS_ORIGINS` | `http://localhost:5173,http://localhost:4000` |

```bash
npm ci
npm run dev        # inicia em http://localhost:3335
```

O ChatbotOSCE não usa banco de dados.

## 7. BFF

```bash
cd anatoquizup/2026-2-AnatoQuizUp-BFF
cp .env.example .env
```

Preencha o `.env`:

| Variável | Valor para instalação local |
| --- | --- |
| `BACKEND_URL`, `QUIZ_SERVICE_URL`, `CHATBOT_OSCE_URL` | Já vêm preenchidas para `localhost:3333`, `3334` e `3335`. |
| `JWT_SECRET_KEY`, `INTERNAL_TOKEN` | Os mesmos valores do passo 3. |
| `GEMINI_API_KEY` | Opcional. Habilita o chat de ajuda durante o estudo. |
| `CORS_ORIGINS` | Já vem com `http://localhost:5173,http://127.0.0.1:5173`. |

```bash
npm ci
npm run dev        # inicia em http://localhost:4000
```

## 8. Web

```bash
cd anatoquizup/2026-2-AnatoQuizUp-Web
cp .env.example .env
```

Confira o `.env`:

| Variável | Valor para instalação local |
| --- | --- |
| `VITE_API_URL` | `http://localhost:4000/api/v1` (endereço do BFF). |
| `VITE_USE_MOCKS` | `false`, para usar os serviços reais. |
| `VITE_AVATAR_DEMO_PASSWORD` | Pode ficar vazia. |

```bash
npm ci
npm run dev        # inicia em http://localhost:5173
```

## 9. Acessar o sistema

Abra <http://localhost:5173> no navegador.

| Perfil | Como acessar |
| --- | --- |
| Administrador | Entre com a conta de administrador criada pelo seed do Usuario-Service (passo 4). |
| Professor | Entre com a conta de professor criada pelo seed (passo 4), ou faça o cadastro de professor na tela inicial. Contas cadastradas pela tela só são liberadas depois que o administrador aprovar. |
| Aluno | Faça o cadastro de aluno na tela inicial e entre com o e-mail e a senha escolhidos. |

## 10. Verificar se tudo está funcionando

Cada serviço responde em `/health`. Com tudo no ar, os cinco endereços abaixo devem responder:

```bash
curl http://localhost:3333/health   # Usuario-Service
curl http://localhost:3334/health   # Quiz-Service
curl http://localhost:3335/health   # ChatbotOSCE
curl http://localhost:4000/health   # BFF
curl -I http://localhost:5173       # Web (HTTP 200)
```

## 11. Problemas comuns

| Sintoma | Causa provável | Solução |
| --- | --- | --- |
| Na tela de login aparece "Não foi possível conectar" | O BFF não está no ar, ou o `VITE_API_URL` do Web está errado. | Confira o terminal do BFF e o `curl http://localhost:4000/health`. Depois de mudar o `.env` do Web, reinicie o `npm run dev`. |
| O BFF registra `ECONNREFUSED 127.0.0.1:3333` (ou `3334`/`3335`) | O serviço daquela porta não está rodando. | Inicie o serviço correspondente (passos 4 a 6). |
| Login retorna 401 logo depois de entrar | `JWT_SECRET_KEY` diferente entre os serviços. | Use exatamente o mesmo valor em todos os `.env` e reinicie os serviços. |
| Chamadas retornam 403 | `INTERNAL_TOKEN` diferente entre o BFF e os serviços. | Use exatamente o mesmo valor em todos os `.env` e reinicie os serviços. |
| `npm run dev` falha com `jest: not found`, `tsx: not found` ou pacote ausente | Dependências não instaladas ou desatualizadas. | Rode `npm ci` dentro da pasta do serviço. |
| O serviço não inicia e lista "Invalid environment variables" | Falta uma variável obrigatória no `.env`. | Preencha as variáveis citadas na mensagem, conforme as tabelas deste manual. |
| Erro de conexão com o banco ao rodar `prisma:migrate` | O contêiner do PostgreSQL não está no ar ou a `DATABASE_URL` não corresponde a ele. | Rode `docker compose ps` na pasta do serviço e confira usuário, senha, porta e nome do banco na `DATABASE_URL`. |
| Simulação OSCE mostra "Serviço de IA ainda não foi habilitado" | ChatbotOSCE sem `GEMINI_API_KEY`, ou BFF sem `CHATBOT_OSCE_URL`. | Preencha as duas variáveis e reinicie o ChatbotOSCE e o BFF. |
| Simulação OSCE mostra falha ao consultar o serviço | A Gemini API está sobrecarregada (erro 503) ou a cota gratuita acabou (erro 429). | Aguarde alguns minutos e tente de novo. O terminal do ChatbotOSCE mostra o código retornado pela Gemini. |
| O Web continua chamando o endereço antigo da API | O Vite guardou a configuração anterior em cache. | Pare o `npm run dev`, apague `node_modules/.vite/` e inicie de novo. |

## 12. Encerrar e remover

Para parar o sistema, encerre cada `npm run dev` com `Ctrl+C` e desligue os bancos:

```bash
cd anatoquizup/2026-2-AnatoQuizUp-Usuario-Service && docker compose down
cd ../2026-2-AnatoQuizUp-Quiz-Service && docker compose down
```

Para apagar também os dados dos bancos e das imagens, use `docker compose down -v` nas mesmas pastas.

## Ambiente completo para testes automatizados

O repositório Web também traz um ambiente que sobe todos os serviços em contêineres de uma só vez, usado nos testes de ponta a ponta. Ele cria contas de teste próprias e usa uma Gemini simulada, com respostas fixas, então não serve como instalação de uso real. As instruções estão em `docker/README.md` do repositório Web.

## Referências

- READMEs de cada repositório, com detalhes de desenvolvimento: [Usuario-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Usuario-Service#readme), [Quiz-Service](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Quiz-Service#readme), [ChatbotOSCE](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-ChatbotOSCE#readme), [BFF](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-BFF#readme) e [Web](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Web#readme).
- [Visão Geral da Arquitetura](../arquitetura/visao-geral.md) e [Visão de Implantação](../arquitetura/visao-implantacao.md).
- [Ambiente de Homologação](ambiente-homologacao.md).

## Histórico de Versão

| Data | Versão | Descrição | Autor(es) | Revisor(es) |
| --- | --- | --- | --- | --- |
| 29/11/2026 | 1.0 | Criação do manual de instalação do produto para a R3 | [Henrique Carvalho](https://github.com/henriquecarv3) e [Rafael Melo](https://github.com/rmatuda) | [João Paulo Lima](https://github.com/jpaulohe4rt) e [Gabriel Freitas](https://github.com/gabrielfreitass1) |