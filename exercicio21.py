user = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if user == "admin" and senha == "1234":
    print(f"Acesso permitido")
else:
    print(f"Acesso negado")