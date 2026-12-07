valor = float(input("Digite o valor da compra: "))
desc_dez = valor  * 0.1 
desc_vinte= valor  * 0.2

if valor <= 100:
	print("Sem desconto!")
elif valor > 100 and valor <= 500:
	print("O desconto é de 10% e o valor final é:",valor - desc_dez)
else:
	print("O desconto é de 20% e o valor final é:",valor - desc_vinte)