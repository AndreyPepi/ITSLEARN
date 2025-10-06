import os

def limpar_terminal():
    os.system("cls")

conta = int(input("Digite o valor da conta: "))
gorjeta_porcentagem = int(input("Digite a porcentagem de gorjeta: "))

limpar_terminal()

valor_gorjeta = conta * (gorjeta_porcentagem / 100)
valor_conta = conta + valor_gorjeta
print(f"O valor total da gorjeta foi de: R${valor_gorjeta:.2f}")
print(f"O valor total da conta é de: R${valor_conta:.2f}")