cargo = input("Digite o cargo (admin, editor, visitante): ")
acao = input("Digite a ação (ler, editar, excluir): ")

if cargo == "admin" and acao in ("ler", "editar", "excluir"):
    print("Ação permitida")
elif cargo == "editor" and acao in ("ler", "editar"):
    print("Ação permitida")
elif cargo == "visitante" and acao == "ler":
    print("Ação permitida")
else:
    print("Ação negada")