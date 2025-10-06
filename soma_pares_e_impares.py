valor_inicial = int(input("Digite um valor inicial: "))
valor_final =  int(input("Digite um valor final: "))

lista_valores = list(range(valor_inicial, valor_final + 1))
lista_pares = []
lista_impares = []

for i in lista_valores:
    if i % 2:
        lista_impares.append(i)
    else:
        lista_pares.append(i)

print("Pares:", lista_pares)
print("Ímpares:", lista_impares)
