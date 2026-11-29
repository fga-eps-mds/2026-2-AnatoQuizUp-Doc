"""Lacunas do Dashboard R3, com motivo. Itens medidos aparecem na tabela de cobertura."""

LACUNAS = [
    ("Jest completo — BFF", "Suíte com 6 testes do proxy ChatbotOSCE vermelhos (502 esperado, 503 retornado desde ac0775f)", "Não medido"),
    ("Integração — BFF", "Mesma causa: teste ia-osce.spec.ts vermelho", "Não medido"),
    ("Sistema e GUI (e2e, Web)", "Exige aplicação completa rodando (BFF, Quiz, Usuario e bancos)", "Não medido"),
    ("E1 defeitos (issues)", "Issues desabilitadas nos repositórios de código; PRs classificados são o proxy", "Proxy por PR"),
    ("Reteste de defeitos", "Nenhum reteste registrado em resultados-testes.md", "Não realizado"),
    ("Índice composto de qualidade", "Sem pesos nem limiares aprovados pelo time", "Não calculado"),
    ("Tentativa 1 de runs reexecutados", "API do GitHub devolve 404 para attempts/1 de runs antigos", "Não disponível pela API"),
]
