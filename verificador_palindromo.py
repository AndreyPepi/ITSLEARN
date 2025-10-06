palavra = input("Digite uma palavra: ")

palavra_reversa = palavra[::-1]
print (palavra_reversa)

if palavra == palavra_reversa:
    print("A palavra é um palíndromo!")
else:
    print(f"A palavra {palavra} não é um palíndromo.")