frase = input("Digite uma frase: ").split(" ")
conjunto_longas = []
for i in frase:
    if len(i) > 8:
        conjunto_longas.append(i)
    else:
        pass

print(conjunto_longas)
