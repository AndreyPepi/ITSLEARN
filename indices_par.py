import os

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

frase_input = input("Digite uma frase: ")
frase_pares = ""

for indice, caractere in enumerate(frase_input):
    if indice % 2 == 0:  # índice par
        frase_pares += caractere

limpar_terminal()
print(f"A frase original é: '{frase_input}'")
print(f"A frase com os índices pares é: '{frase_pares}'")
