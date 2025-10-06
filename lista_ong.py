import os
def limpar_terminal():
    os.system("cls")

lista_nomes = []
nome_input = ""

limpar_terminal()

while nome_input != "sair":
    nome_input = input("Digite um nome para adicionar à lista ou digite 'sair' para sair do sistema: ")
    if nome_input != "sair":
        lista_nomes.append(nome_input)
    else:
        pass

limpar_terminal()
for i in lista_nomes:
    print(i)