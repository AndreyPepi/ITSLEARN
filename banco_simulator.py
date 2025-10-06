import os

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

limpar_terminal()
print("=" * 35)
print("{:^35}".format("Welcome to bank simulator!"))
print("=" * 35)

valor_sacado = int(input("Digite o valor a ser sacado: R$ "))
limpar_terminal()

maior_cedula_presente = 50
unidades_50 = 0
unidades_20 = 0
unidades_10 = 0
unidades_5 = 0
unidades_2 = 0
unidades_1 = 0

while True:
    if valor_sacado >= maior_cedula_presente:
        valor_sacado -= 50
        unidades_50 += 1

# tudo cagado kkk
