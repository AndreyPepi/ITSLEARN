frase = input("Digite uma frase: ")
contador_letras = 0

for i in frase:
    if i != " ":
        contador_letras = contador_letras + 1
    else:
        pass

print("nesta frase há",contador_letras,"letras!")