import os

def limpar_terminal():
    os.system("cls")

while True:
    try:
        valor = int(input("Digite um número inteiro:"))
        break
    except ValueError:
        limpar_terminal()
        print("Digite um número inteiro!")

if valor % 2 == 0:
    limpar_terminal()
    print(f"O valor inserido ({valor}) é par!")
else:
    limpar_terminal()
    print(f"O valor inserido ({valor}) é ímpar!")