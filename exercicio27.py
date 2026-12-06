user = input("Digite o usuário: ")
senha = input("Digite a senha: ")
opcoes =["admin", "user"]

if user in opcoes and senha == "1234":
    print("Acesso permitido")
else:
    print("Acesso negado")