import os

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

limpar_terminal()
frase_input = input("Digite uma frase: ")
letra_input = input("Digite uma letra: ")
limpar_terminal()
quantidade_letra = 0
existe = ""

for i in frase_input:
    if i == letra_input:
        quantidade_letra = quantidade_letra + 1
    else:
        pass

if quantidade_letra > 1:
    existe = "existem"
else:
    existe = "existe"

print(f"Dentro da frase ({frase_input}) {existe} {quantidade_letra} '{letra_input}'.")