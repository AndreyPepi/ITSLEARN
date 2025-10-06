frase = input("Digite uma frase: ").lower()
contador_vogais = 0

for i in frase:
    if i in "aeiou":
        contador_vogais += 1
    else:
        pass

print(contador_vogais)

frase.z