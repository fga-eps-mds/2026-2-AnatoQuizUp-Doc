# Validação parcial — 11/12/2026

| Verificação | Resultado |
| --- | --- |
| Git inicial | Árvore de documentação limpa na branch `docs/manual-usuario`; nenhuma alteração preexistente identificada |
| Autenticação | As três contas de demonstração acessaram suas páginas iniciais em contextos separados |
| Fluxos | Consulta de telas registrada no [mapeamento](mapeamento.md); criação de questões, listas, turmas e publicação de casos não foi concluída |
| Capturas | 25 PNG no repositório, dos quais 23 são referenciados no manual; duas capturas públicas originais preservadas separadamente |
| Credenciais | Busca textual sem valores de acesso nos arquivos novos; OCR das 25 imagens sem endereço de e-mail, CPF ou segredo detectado; recortes incorporados inspecionados visualmente |
| Build | `.venv/bin/mkdocs build --site-dir /private/tmp/anatoquizup-manual-site`: sucesso; avisos informativos de duas páginas antigas fora do menu |
| Site | Playwright abriu o manual consolidado pelo menu Operação, verificou carregamento das 23 imagens referenciadas, âncoras e ausência de rolagem horizontal em largura de 390 px |
| Revisão visual do site | Seções dos três perfis examinadas em largura desktop; layout móvel verificado quanto à largura, sem inspeção visual detalhada |
| Links | Âncoras internas do manual verificadas; não houve auditoria exaustiva dos destinos externos |
| `git diff --cached --check` | Sem erros após correção de espaços finais e inclusão dos arquivos novos no índice |

Atualização posterior: o manual foi consolidado em `docs/operacao/manual-de-uso.md`. A exploração incluiu respostas, conclusão de quiz, conversa com paciente, alteração de avatar e compra de dois itens virtuais na conta de demonstração. A abertura do cadastro OSCE criou dois rascunhos sem título involuntariamente; detalhes e pendências estão no [mapeamento](mapeamento.md). O resultado completo do encerramento OSCE e várias operações ainda não foram confirmados. A identidade do deploy em relação à tag R3 não foi confirmada.
