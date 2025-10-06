input_1 = input("Digite um número inteiro: ")
input_2 = input("Digite outro número inteiro: ")
input_1 = int(input_1)
input_2 = int(input_2)

produto = input_1 * input_2
soma = input_1 + input_2

if produto >= 1000:
    print (f"O produto entre {input_1} e {input_2} é: {produto}")
else:
    print (f"O resultado da soma entre {input_1} e {input_2} é: {soma}")