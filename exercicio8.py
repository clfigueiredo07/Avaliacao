n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

soma = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2

print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")

if n2 != 0:
    divisao = n1 / n2
    print(f"Divisão: {divisao}")
else:
    print("Divisão: não é possível dividir por zero.")
