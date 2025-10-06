import random

CPF = ""
soma_multiplicacao = 0 
contador_regressivo_1 = 10 

for i in range(9):
    CPF += str(random.randint(0, 9))

for i in CPF[:9]:
    soma_multiplicacao = soma_multiplicacao + (contador_regressivo_1 * int(i))
    contador_regressivo_1 -= 1

soma_multiplicacao = soma_multiplicacao * 10

primeiro_digito = soma_multiplicacao % 11

if primeiro_digito > 9:
    primeiro_digito = 0
else:
    pass

contador_regressivo_2 = 11
soma_multiplicacao_2 = 0

for i in CPF[:10]:
    soma_multiplicacao_2 = soma_multiplicacao_2 + (contador_regressivo_2 * int(i))
    contador_regressivo_2 -= 1

soma_multiplicacao_2 = soma_multiplicacao_2 * 10

segundo_digito = soma_multiplicacao_2 % 11

if segundo_digito > 9:
    segundo_digito = 0
else:
    pass

CPF = CPF + str(primeiro_digito) + str(segundo_digito)

print(f"O CPF Gerado é: {CPF}")
print(f"O primeiro dígito do CPF é {primeiro_digito} e o segundo é {segundo_digito}!")
