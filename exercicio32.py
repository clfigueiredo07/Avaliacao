letras = list("abcdefghijklmnopqrstuvwxyz")
numeros = list("0123456789")
senha = input("Digite uma senha: ").lower()

possui_n = False
possui_l = False

for i in senha:
	if i in letras:
		possui_l = True
	if i in numeros:
		possui_n = True
		
list(senha)
tam = len(senha)
		
if possui_l and possui_n and tam >= 6:
	print("Senha Valida")
else:
	print("Senha inválida")
	