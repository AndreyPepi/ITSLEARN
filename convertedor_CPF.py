import os

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

CPF = input("Digite um CPF: ")
CPF = CPF.replace(".", "").replace("-", "")

valor_multiplicacao = 10
soma_multiplicacao = 0

valor_multiplicacao = int(valor_multiplicacao)
soma_multiplicacao = int(soma_multiplicacao)

for i in CPF[:9]:
    soma_multiplicacao = soma_multiplicacao + (int(i) * valor_multiplicacao)
    valor_multiplicacao = valor_multiplicacao - 1

resto = soma_multiplicacao % 11

if resto < 2:
    decimo_digito = 0
else:
    decimo_digito = 11 - resto

valor_multiplicacao_2 = 11
soma_multiplicacao_2 = 0

for i in CPF[:10]:
    soma_multiplicacao_2 = soma_multiplicacao_2 + (int(i) * valor_multiplicacao_2)
    valor_multiplicacao_2 = valor_multiplicacao_2 - 1

resto_2 = soma_multiplicacao_2 % 11

if resto_2 < 2:
    decimo_primeiro_digito = 0
else:
    decimo_primeiro_digito = 11 - resto_2

print(f"O primeiro dígito verificador do CPF é {decimo_digito}")
print(f"O segundo dígito verificador do CPF é {decimo_primeiro_digito}")