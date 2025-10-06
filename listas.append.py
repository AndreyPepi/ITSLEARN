import os
def limpar_terminal():
    os.system("cls")

limpar_terminal()

# lista_tarefas = ["Lavar louça", "Escovar os dentes", "Fazer compras", "Estudar"]

# lista_tarefas.append("Passear com o cachorro")
# lista_tarefas.remove("Escovar os dentes")

# for i in lista_tarefas:
#     print(i)

lista_itens = "caneta", "papel", "caderno", "lapis", "lapiseira", "borracha", "apontador"

item_escolhido = input("Digite um item para ser consultado: ")

# if item_escolhido in lista_itens:
#     print(f"O item {item_escolhido} está disponível!")
# else: 
#     print(f"O item {item_escolhido} não está disponível!")

for i in lista_itens:
    if i == item_escolhido:
        print(f"O item {item_escolhido} está disponível!")
    elif item_escolhido not in lista_itens: 
        print(f"O item {item_escolhido} não está na lista.")
        break