valor_1 = int(input("Digite o primeiro número: "))
valor_2 = int(input("Digite o segundo número: "))
valor_3 = int(input("Digite o terceiro número: "))
valor_4 = int(input("Digite o quarto número: "))
valor_5 = int(input("Digite o quinto número: "))

lista_valores = []

for i in range(1,6):
    lista_valores.append(globals()[f'valor_{i}'])

maior_valor = max(lista_valores)
print(maior_valor)