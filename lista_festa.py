import os
def limpar_terminal():
    os.system("cls")

limpar_terminal()

lista_convidados = ["Tião","Clebinho","Sujeito"]

convidado_novo = input("Digte o nome do novo convidado: ")
posicao_convidado = int(input("Digite o número da posição do novo convidado: "))

lista_convidados.insert(posicao_convidado - 1, convidado_novo)

print(lista_convidados)