produto = input("Digite o nome do produto: ")
qtd = int(input("Digite a quantidade: "))
preço = float(input("Digite o preço unitário: "))
total = qtd * preço

print(f"Produto: {produto}")
print(f"Quantidade: {qtd}")
print(f"Preço unitário: R$ {preço:.2f}")
print(f"Valor total da compra: R$ {total:.2f}")