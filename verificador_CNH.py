import os
def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
limpar_terminal()

idade = int(input("Digite a sua idade:"))

if idade >= 18:
    print("Pode tirar CNH!")
else:
    print("Não pode tirar CNH!")