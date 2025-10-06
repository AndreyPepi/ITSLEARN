import os

def limpar_terminal():
    os.system("cls")

lista = ["Carlos","João","Sergio","Tião"]

limpar_terminal()

nome_errado = input("Digite o nome que está incorreto: ")
nome_correto = input("Digite o nome que está correto: ")

posicao_nome_errado = lista.index(nome_errado)

lista.remove(nome_errado)
lista.insert(posicao_nome_errado, nome_correto)

limpar_terminal()

print(lista)