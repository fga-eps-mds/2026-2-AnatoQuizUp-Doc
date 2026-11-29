"""Lacunas do Dashboard R3, com motivo. Fonte única para a tabela de estado."""

LACUNAS = [
    ("Cobertura unitária Jest", "Quiz-Service medido; demais repositórios conforme registros em coletas-r3/", "Parcial"),
    ("Cobertura por nível de teste", "O Sonar e os repositórios não separam unitário, integração, sistema e GUI", "Não medido na fonte"),
    ("E1 defeitos (issues dos repositórios de código)", "Consulta de 28/11 não encontrou issues reais; PRs são o registro usado", "Proxy por PR"),
    ("Reteste de defeitos", "Nenhum reteste registrado em resultados-testes.md", "Não realizado"),
    ("Índice composto de qualidade", "Sem pesos nem limiares aprovados pelo time", "Não calculado"),
    ("Q-Rapids como hierarquia oficial", "Aguarda referência e validação do professor", "Provisório"),
    ("Cobertura Jest do BFF", "6 testes do proxy ChatbotOSCE vermelhos na main (ia-osce.spec.ts espera 502; código responde 503 desde ac0775f). Cobertura não registrada até a suíte passar.", "Não medido"),
    ("Cobertura Jest do Web", "Medida na main c1ba8d5 (139 suítes, 1137 testes passando); registro em coletas-r3/jest/Web/", "Medido"),
    ("Cobertura Jest do Usuario-Service", "Medida na main 5b4966d (58 suítes, 512 testes passando); banco de teste recriado; registro em coletas-r3/jest/Usuario-Service/", "Medido"),
    ("Cobertura Jest do ChatbotOSCE", "Medida na main 4fd2977 (5 suítes, 84 testes passando); sem banco; registro em coletas-r3/jest/ChatbotOSCE/", "Medido"),
]