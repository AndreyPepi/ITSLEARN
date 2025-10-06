palavra_inicial = input("Digite uma palavra: ")
contador_indice = len(palavra_inicial) - 1
palavra_invertida = ""

while contador_indice >= 0:
    palavra_invertida += palavra_inicial[contador_indice]
    contador_indice -= 1

print(f"A palavra invertida é: {palavra_invertida}")
