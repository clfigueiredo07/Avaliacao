idade = int(input("Digite a idade: "))
documento = input("Tem documento? (sim/não): ")

if idade >= 18 and documento in ("sim", "Sim"):
    print(f"Entrada permitida")
else:
    print(f"Entrada negada")

    