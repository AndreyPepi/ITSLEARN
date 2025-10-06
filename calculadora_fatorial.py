import os
def limpar_terminal():
    os.system('cls')
limpar_terminal()

valor = int(input("Digite um número para fatorizar: ")) + 1
list_valor = []

valor_para_contagem = valor

while valor_para_contagem > 1:
    list_valor.append(valor_para_contagem - 1)
    valor_para_contagem = valor_para_contagem - 1

# dropei, teria que reestruturar todo o pra fazer direito, e eu já escrevi mtas linhas, num compensa
