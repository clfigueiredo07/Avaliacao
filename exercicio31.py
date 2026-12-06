print("Digite sua area de interesse!")
interesse = input("Suas opções são-\nTecnologia\nArtes\nEsportes: ").lower()
print("Agora digite seu nível!")
nivel = input("Suas opções são-\nAvançado\nIniciante:").lower()  

if interesse == "esportes":
    print("Curso Geral")
elif nivel == "iniciante":
    print("Curso Básico!")
elif nivel == "avançado":
    print("Curso avançado!")
else:
    print("Erro em uma das Opções!")