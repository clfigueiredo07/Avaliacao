caractere = input("Digite um caractere: ").lower()

if caractere in "abcdefghijklmnopqrstuvwxyz":
    print(f"-{caractere}- é uma letra")
elif caractere in "0123456789":
    print(f"-{caractere}- é um número")
else:
    print(f"Outro símbolo")
 