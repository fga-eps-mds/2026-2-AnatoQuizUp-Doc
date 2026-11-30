# 6. Brainstorming de funcionalidades

## Contextualização

O brainstorming traduz objetivos e jornadas em possibilidades de interação. Seus cartões registram **ideias**; o [sequenciador](sequenciador.md) e o [backlog](../../backlog/visao-geral.md) fazem seleção e refinamento posteriores. Repetições de uma mesma ação entre ideação e clusters foram consolidadas nesta tabela.

![Cartão do brainstorming sobre simulação OSCE](../../assets/images/lean-inception/figjam-ideia.png)

*Ideia registrada na atividade 6, cujo recorte implementado é descrito abaixo.*

## Resultado produzido

| Grupo do [quadro 6](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-702) | Funcionalidades levantadas | Persona e tratamento posterior |
| --- | --- | --- |
| Acesso e perfil | Cadastro, login, recuperação de senha, disciplina, tema e nível, histórico e recomendações | Mariana; autenticação herdada, disciplina e recomendações requerem conferência; EP06/EP02 |
| Quiz | Iniciar por tema, responder questões com imagens, consultar explicação, filtrar por assunto, revisar erros | Mariana; parte herdada, revisão específica pendente no retrato da R2; imagens fora do recorte R2; EP02 |
| Agente inteligente | Perguntar durante quiz, solicitar explicação simplificada, explicação baseada em erros e exemplos | Mariana; chat de ajuda existe no BFF; contextualização adicional e demais variações requerem comprovação própria; EP04 |
| Paciente virtual OSCE | Selecionar cenário, entrevistar por texto, consultar dados, registrar hipótese e receber feedback | Mariana; simulação com três casos fixos, conversa e feedback já implementada; autoria dinâmica e imagens clínicas posteriores; EP05 |
| Gamificação e loja | Personalizar avatar, XP, moedas, ranking, loja e itens | Mariana; distribuídas entre R1, R2 e refinamentos posteriores; EP01 |
| Professora | Criar listas, consultar resultados, validar questões e imagens de IA, preparar casos OSCE e estatísticas | Laura; listas herdadas, acompanhamento ampliado/curadoria R3, geração de imagens posterior; EP03/EP04 |
| Administração | Verificar consistência de IA, conceder e retirar permissões | Renata; permissões como apoio, monitoramento completo requer definição; EP06 |

O mural ainda inclui “filtrar questões por tipo” em uma decomposição. O próprio [Canvas](canvas-mvp.md) contém nota explícita para **retirar esse filtro das funcionalidades do MVP**; manter o cartão no registro de ideias não reintroduz o requisito. Também aparecem missões mensais em uma etapa posterior de decomposição, sem aprovação conhecida no backlog.

## O que decidimos

O [backlog](../../backlog/visao-geral.md) relaciona os grupos aos épicos EP01–EP06, mas registra status distintos: herdado, parcial, integrado, OSCE implementado e não iniciado. O mural não marca todas as ideias como aprovadas. O valor educacional e o fechamento dos fluxos orientam a seleção antes da ampliação da IA.

## Impacto no projeto

As ideias alimentaram a [revisão técnica](revisao.md), as [cinco ondas](sequenciador.md) e as histórias do backlog. A existência de card para paciente virtual, geração de imagem ou recomendação de estudos não autoriza dizer que integra a entrega mínima de 2026.2.

## Evidências e histórico

[Quadro 6 e clusters](https://www.figma.com/board/IwsqM1gCmdrS2ZrR8HgRGz/Vis%C3%A3o-do-Produto-AnatoQuizUP-2026-2?node-id=104-702) · [backlog](../../backlog/visao-geral.md) · [R2](../../backlog/release-2.md).

| Versão | Data | Registro | Autor/revisor |
| --- | --- | --- | --- |
| 1.0 | 29/11/2026 | Reagrupamento rastreável das ideias e estados posteriores | [Letícia Torres Soares](https://github.com/leticiatmartins); revisão não registrada |
