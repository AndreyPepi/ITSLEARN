import os, time
def limpar_terminal():
    os.system("cls")

lista_compras = []

while True:
    opcao_escolhida = input("Selecione uma opção: \n[i]nserir\n[a]pagar\n[l]istar\n[s]air\n")

    if opcao_escolhida not in ["i", "a", "l", "s"]:
        for i in range(5):  # repete 5 vezes
            limpar_terminal()
            print("Digite uma opção válida" + "." * i)  # adiciona os pontos
            time.sleep(0.5)
            limpar_terminal()
        pass

    if opcao_escolhida == "i":
        limpar_terminal()
        item_inserir = input("Digite o item que deseja inserir na lista: ")
        lista_compras.append(item_inserir)
        limpar_terminal()
        pass

    elif opcao_escolhida == "a":
        if len(lista_compras) > 0:
            limpar_terminal()
            print(lista_compras)
            item_apagar = input("Digite um item para apagar: ")
            lista_compras.remove(item_apagar)
            limpar_terminal()
        else:
            print("Não há itens na lista de compras!")
            limpar_terminal()
        pass

    elif opcao_escolhida == "l":
        if len(lista_compras) > 0:
            limpar_terminal()
            print(lista_compras)
        else:
            print("Não há itens na lista de compras!")
            limpar_terminal()
        pass

    elif opcao_escolhida == "s":
        limpar_terminal()
        print("Adios!")
        break