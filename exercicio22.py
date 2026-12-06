n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
operacao = input("Digite a operação desejada: (+, -, *, /): ")

if operacao == "+":
    print(f"Resultado:  {n1 + n2}")
elif operacao == "-":
    print(f"Resultado: {n1 - n2}")
elif operacao == "*":
    print(f"Resultado: {n1 * n2}")
elif operacao == "/":
    if n2 != 0:
        print(f"Resultado: {n1 / n2}")
    else:
        print(f"Divisão por zero")
