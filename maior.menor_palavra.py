import os
def limpar_terminal():
    os.system("cls")
limpar_terminal()

primeira_palavra = input("Digite a primeira palavra: ")
segunda_palavra = input("Digite a segunda palavra: ")
terceira_palavra = input("Digite a terça palavra: ")
quarta_palavra = input("Digite a quarta palavra: ")
quinta_palavra = input("Digite a quinta palavra:")
sexta_palavra = input("Digite a sexta palavra: ")
setima_palavra = input("Digite a sétima palavra: ")
oitava_palavra = input("Digite a oitava palavra: ")
nona_palavra = input("Digite a nona palavra: ")
decima_palavra = input("Digite a décima palavra: ")

tamanho_menor_palavra = 999
menor_palavra = ""
tamanho_maior_palavra = 0
maior_palavra = ""

lista_palavras = [primeira_palavra] + [segunda_palavra] + [terceira_palavra] + [quarta_palavra] + [quinta_palavra] + [sexta_palavra] + [setima_palavra] + [oitava_palavra] + [nona_palavra] + [decima_palavra]

for i in lista_palavras:
    if len(i) < tamanho_menor_palavra:
        tamanho_menor_palavra = len(i)
        menor_palavra = i
    elif len(i) > tamanho_maior_palavra:
        tamanho_maior_palavra = len(i)
        maior_palavra = i
    else:
        pass

limpar_terminal()
print(f"A quantidade de caracteres da menor palavra '{menor_palavra}' é: {tamanho_menor_palavra}")
print(f"A quantidade de caracteres da maior palavra '{maior_palavra}' é: {tamanho_maior_palavra}")