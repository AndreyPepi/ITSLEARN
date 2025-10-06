import os, time

#criação da função e primeira execução para limpar terminal
def limpar_terminal():
    os.system("cls")
limpar_terminal()

#Variáveis globais vazias
lista_desfazer = []
lista_tarefas = []
escolha = ""

# Laço de repetição responsável por rodar o "core" do sistema
while escolha != "sair":
    #Inicialização do sistema, gerando primeiro input, retornado a cada execução do while...
    print("Comandos: listar, desfazer, refazer")
    escolha = input("Digite uma tarefa ou comando: ")

    #Se a escolha for igual a "listar", então limpa o terminal, percorre todos os indices da lista de tarefas e os exibe na tela com f string para tópicos.
    if escolha == "listar":
        limpar_terminal()
        print("Listando Tarefas:")
        for i in lista_tarefas:
            print(f"- {i}")

    #Se a escolha for igual a "desfazer", então limpa o terminal, adiciona o ultimo indice de lista_tarefas para lista_desfazer
    #remove o ultimo indice de lista_tarefas
    #printa o feedback na tela
    elif escolha == "desfazer":
        limpar_terminal()
        lista_desfazer.append(lista_tarefas[-1])
        print(f"Removido último item da lista de tarefas. ({lista_tarefas[-1]})")
        lista_tarefas.remove(lista_tarefas[-1])

    #Se a escolha for igual a "refazer", então adiciona o ultimo indice de lista_desfazer para lista_tarefas
    #apaga o ultimo indice de lista_desfazer
    #printa o feedback na tela
    elif escolha == "refazer":
        lista_tarefas.append(lista_desfazer[-1])
        lista_desfazer.remove(lista_desfazer[-1])
        print(f"Acrescentado último item apagado da lista. ({lista_tarefas[-1]})")

    #Se a escolha do user não for nenhuma das opções acima, nem "sair"
    #limpa o terminal
    #adiciona o input do usuário para o ultimo indice de lista_tarefas
    #printa o feedback na tela
    else:
        limpar_terminal()
        lista_tarefas.append(escolha)
        print(f"Tarefa '{escolha}' adicionada à lista!\n")

#se o user digitar "sair", o programa sai do While e vem aqui para exibir uma animação de saída.
for i in range(4):
    limpar_terminal()
    print("saindo." + "." * i)
    time.sleep(0.4)
#deixa o terminal limpo após sair
limpar_terminal()