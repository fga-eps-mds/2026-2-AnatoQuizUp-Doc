# Automação do manual

Os scripts usam o Playwright instalado no checkout irmão `2026-2-AnatoQuizUp-Web` e, por padrão, o Google Chrome em `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. Em outra instalação, defina `PLAYWRIGHT_MODULE` como o caminho absoluto para o módulo `playwright` e `CHROME_PATH` como o executável do navegador. `BASE_URL` pode substituir a URL de homologação.

Na raiz do repositório de documentação:

```sh
node scripts/manual-usuario/capturar.cjs
```

Esse comando atualiza duas imagens públicas e seus dois recortes, sem autenticação. Inspecione-as antes de incorporá-las a uma publicação. O script não cobre capturas autenticadas nem fluxos complexos.

Para uma exploração de leitura, disponibilize no ambiente do processo `STUDENT_EMAIL`, `STUDENT_PASSWORD`, `TEACHER_EMAIL`, `TEACHER_PASSWORD`, `ADMIN_EMAIL` e `ADMIN_PASSWORD`, sem gravar valores em arquivos versionados, e execute:

```sh
node scripts/manual-usuario/explorar.cjs
```

Cada perfil usa um contexto independente. `ONLY_ROLE` restringe os perfis, separados por vírgulas. As capturas exploratórias são gravadas em `/private/tmp/anatoquizup-jornadas`, devem ser tratadas como potencialmente sensíveis e precisam de inspeção visual antes de qualquer uso. O script não salva cookies nem estado de autenticação; as mensagens de rota não comprovam que todas as operações funcionam.

Por padrão a exploração não responde questões nem inicia atendimento. `EXECUTAR_ACOES=1` permite essas ações e altera o histórico da conta de demonstração. `MODO_LOJA=1` explora a seleção de um item; a confirmação exige também `CONFIRMAR_COMPRA=1` e altera o saldo. `MODO_INVENTARIO=1` consulta o inventário. Não execute ações em contas reais. Abrir **Novo caso** foi removido da automação porque cria um rascunho imediatamente. A captura automatizada ainda não cobre todos os fluxos, e imagens provisórias não são publicadas automaticamente.
