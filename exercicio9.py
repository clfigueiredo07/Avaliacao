n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

potencia = n1 ** n2
print(f"Potência: {potencia}")

if n2 != 0:
    divisao_int = n1 // n2
    resto = n1 % n2
    print(f"Divisão inteira: {divisao_int}")
    print(f"Resto da divisão: {resto}")
else:
    print("Resto e divisão inteira: não é possível dividir por zero.")
