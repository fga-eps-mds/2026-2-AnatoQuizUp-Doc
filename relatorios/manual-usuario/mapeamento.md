# Mapeamento e pendências do manual — revisão parcial

Verificação em 11/12/2026, na [homologação](https://anatoquizup-homolog-2026-2.netlify.app/), com navegação de leitura por Playwright. Referência solicitada: [R3](https://github.com/fga-eps-mds/2026-2-AnatoQuizUp-Doc/releases/tag/R3). A identidade exata do deploy não foi confirmada. O frontend local estava no commit `714ac30` e não corresponde integralmente ao menu observado; rotas e testes locais são pistas, não prova da implantação.

**Critério:** “Disponível parcialmente” significa que a entrada ou consulta foi observada, mas não o fluxo completo. As rotas indicadas foram observadas no navegador; não implicam que o acesso direto funcione. “Implementada, mas não verificável” representa evidência documental ou de código, sem validação do resultado nesta rodada; não é uma afirmação de defeito.

| ID | Perfil | Funcionalidade | Rota | Fluxo principal | Evidência | Status |
| --- | --- | --- | --- | --- | --- | --- |
| AC-01 | Todos | Entrada e autenticação | `/`, `/login` | Abrir entrada e autenticar | Capturas públicas e login nos três perfis | Disponível e verificada |
| AC-02 | Todos | Cadastro e recuperação | `/login` | Escolher opção e concluir | Opções visíveis; conclusão não executada | Disponível parcialmente |
| AC-03 | Todos | Sair | Áreas autenticadas | Encerrar sessão | Opção no menu; não acionada | Disponível parcialmente |
| AL-01 | Aluno | Quiz | `/aluno/quiz/escolha` | Selecionar dificuldade e tema, responder | Quatro respostas e conclusão acionadas; progresso e histórico atualizados; tela final não observada | Disponível parcialmente |
| AL-02 | Aluno | Casos OSCE | `/aluno/osce` | Escolher caso, conversar e receber avaliação | Pergunta e resposta verificadas; encerramento não concluiu em 60 s; US24–US27 | Disponível parcialmente |
| AL-03 | Aluno | Desempenho | `/aluno/dashboard` | Consultar indicadores | Tela de evolução observada; US19 | Disponível e verificada |
| AL-04 | Aluno | Turmas e listas | `/aluno/turmas` | Consultar turma e responder lista | Relação de turmas observada; US09–US10 | Disponível parcialmente |
| AL-05 | Aluno | Amigos | `/aluno/amigos` | Buscar, convidar e gerenciar colegas | Tela Minha Rede observada | Disponível parcialmente |
| AL-06 | Aluno | Ranking | `/aluno/ranking` | Consultar posição e progressão | Tela observada; US05 | Disponível parcialmente |
| AL-07 | Aluno | Missões | `/aluno/missoes` | Consultar e completar metas | Tela diária observada; US18 | Disponível parcialmente |
| AL-08 | Aluno | Conquistas | `/aluno/conquistas` | Consultar marcos | Tela observada | Disponível parcialmente |
| AL-09 | Aluno | Loja, moedas e inventário | `/aluno/loja` | Consultar e adquirir itens | Duas compras confirmadas pela redução do saldo, catálogo e inventário; uso de outros itens não verificado; US03, US36–US39 | Disponível parcialmente |
| AL-10 | Aluno | Histórico e revisão | `/aluno/historico` | Consultar sessões e revisar erros | Histórico observado; US08 | Disponível parcialmente |
| AL-11 | Aluno | Avatar e perfil | `/aluno/perfil/avatar` | Personalizar e salvar | Editor, alteração e confirmação de salvamento observados; US01–US02, US36–US39 | Disponível e verificada para personalização; inventário parcial |
| PR-01 | Professor | Questões | `/professor/questoes` | Consultar, criar e editar | Banco e três etapas do formulário com exemplo fictício examinados; gravação e edição não executadas | Disponível parcialmente |
| PR-02 | Professor | Casos OSCE | `/professor/osce` | Consultar e configurar casos | Listagem e quatro etapas do editor de rascunho examinadas; publicação não executada; US24–US27 | Disponível parcialmente |
| PR-03 | Professor | Listas | `/professor/lista` | Consultar, criar e publicar | Listagem e formulário inicial examinados; gravação e publicação não executadas; US09–US10 | Disponível parcialmente |
| PR-04 | Professor | Turmas e alunos | `/turmas` | Consultar e gerenciar turmas | Turmas da conta, formulário inicial e detalhes de uma turma examinados; criação não executada | Disponível parcialmente |
| PR-05 | Professor | Ranking e desempenho | `/professor/ranking`, `/turmas/:id` | Consultar ranking e dashboard da turma | Abas e filtros do ranking, indicadores agregados, gráficos por tema e cartões por lista examinados; detalhamento individual não confirmado; US41–US45 | Disponível parcialmente |
| AD-01 | Administrador | Gestão de usuários | `/admin/dashboard` | Consultar e gerenciar contas | Painel e listagem carregaram; operações de moderação não executadas | Disponível parcialmente |
| PD-01 | Professor | Critérios e feedback OSCE | Editor de `/professor/osce` | Configurar e avaliar | Campos e salvamento de um item da rubrica examinados em rascunho de teste; aplicação de avaliação não confirmada | Disponível parcialmente |

Não houve base suficiente para classificar itens como planejados e não implementados ou indisponíveis/com defeito. A ausência de uma classificação não constitui comprovação de disponibilidade. Para o histórico de escopo e ressalvas de aceite, consulte [histórias planejadas × aceitas](../../docs/relatorios/historias-planejadas-aceitas.md).

## Pendências

### Ocorrência durante a exploração de 11/12/2026

Na conta de demonstração do professor, a seleção de **Novo caso** criou automaticamente um rascunho OSCE sem título antes de qualquer confirmação. O comportamento não era conhecido antes da interação: a listagem passou de três para quatro casos. Uma segunda abertura ocorreu antes de perceber a criação; a listagem posterior confirmou cinco casos, incluindo dois rascunhos sem título. A automação foi corrigida para não selecionar essa ação. Os registros foram preservados porque sua exclusão não foi autorizada. A equipe responsável deve identificar os rascunhos de teste e decidir seu tratamento.

Na exploração posterior, ambos os rascunhos gerados nesta sessão receberam o título fictício **Caso didático - dor torácica**; um deles também recebeu dados de exemplo. Eles continuam em rascunho e não foram publicados. A automação passou a aguardar a listagem e localizar o título de teste antes de abrir o caso.

Na conta de aluno de demonstração, foram adquiridos dois fundos virtuais durante a verificação autorizada da loja. O segundo foi selecionado por um seletor genérico após o primeiro já estar adquirido; a automação foi alterada para exigir correspondência exata do item na janela de confirmação e exigir uma opção explícita para comprar. Ambos foram encontrados posteriormente no inventário.

- Identificar o commit do deploy e confrontá-lo com a tag R3 e o código mais recente do frontend.
- Investigar cadastro, recuperação e saída; acessar detalhes de listas e missões semanais e verificar equipar ou remover itens do inventário.
- Validar quiz, respostas, feedback e OSCE completo em ambiente demonstrativo apropriado, preservando dados compartilhados.
- Validar gravação e edição de questões, listas e turmas em ambiente isolado; verificar publicação de casos OSCE e acompanhamento individual.
- Verificar operações administrativas autorizadas sem alterar contas, permissões ou estados de terceiros.
- Ampliar as capturas e instruções dos fluxos que permanecem parciais; conferir visualmente o layout móvel em revisão posterior.
