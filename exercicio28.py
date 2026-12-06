n = int(input("Digite um número: "))

if 1 <= n <= 10 and n not in (5, 7):
    print("Está entre 1 e 10 e não é 5 nem 7")
else:
    print("Não atende às condições")