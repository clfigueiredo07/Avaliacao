idade = int(input("Digite a idade: "))

if idade >= 0 and idade <= 12:
    print(f"{idade} anos é Criança")
elif idade >= 13 and idade <= 17:
    print(f"{idade} anos é Adolescente")
elif idade >= 18 and idade <= 59:
    print(f"{idade} anos é Adulto")
else:
    print(f"{idade} anos é Idoso")
