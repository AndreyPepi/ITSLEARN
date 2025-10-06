import os
os.system("cls")

restaurantes = [{"Nome":"Pizza Planet","Categoria":"Pizzaria","Ativo":False},
                {"Nome":"Starsucks","Categoria":"Cafeteria","Ativo":True},
                {"Nome":"Churrascaria suspeita","Categoria":"Churrascaria","Ativo":False}]

def exibir_nome_programa():
    print("""
██╗████████╗░██████╗  ██████╗░░█████╗░███╗░░██╗░██████╗░░█████╗░
██║╚══██╔══╝██╔════╝  ██╔══██╗██╔══██╗████╗░██║██╔════╝░██╔══██╗
██║░░░██║░░░╚█████╗░  ██████╔╝███████║██╔██╗██║██║░░██╗░██║░░██║
██║░░░██║░░░░╚═══██╗  ██╔══██╗██╔══██║██║╚████║██║░░╚██╗██║░░██║
██║░░░██║░░░██████╔╝  ██║░░██║██║░░██║██║░╚███║╚██████╔╝╚█████╔╝
╚═╝░░░╚═╝░░░╚═════╝░  ╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝░╚═════╝░░╚════╝░
""")

def exibir_opcoes():
    print("1. Cadastrar restaurante")
    print("2. Listar Restaurante")
    print("3. Ativar restaurante")
    print("4. Sair\n")

def finalizar_app():
    os.system("cls")
    print("Saindo...")

def voltar_ao_menu():
    input(f"Pressione ENTER para retornar ao menu.")
    os.system("cls")
    main()

def opcao_invalida():
    print("Opção inválida!\n")
    voltar_ao_menu()

def cadastrar_novo_restaurante():
    os.system("cls")
    print("""
█▀▀ ▄▀█ █▀▄ ▄▀█ █▀ ▀█▀ █▀█ ▄▀█ █▀█   █▀█ █▀▀ █▀ ▀█▀ ▄▀█ █ █ █▀█ ▄▀█ █▄ █ ▀█▀ █▀▀
█▄▄ █▀█ █▄▀ █▀█ ▄█  █  █▀▄ █▀█ █▀▄   █▀▄ ██▄ ▄█  █  █▀█ █▄█ █▀▄ █▀█ █ ▀█  █  ██▄
""")
    nome_restaurante = input("Digite o nome do restaurante: ")
    categoria = input(f"Digite o nome da categoria do {nome_restaurante}: ")
    dados_do_restaurante = {"Nome":nome_restaurante,"Categoria":categoria,"Ativo":False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante '{nome_restaurante}' foi cadastrado com sucesso!")
    input("Pressione ENTER para retonar ao menu principal")
    main()

def listar_restaurantes():
    os.system('cls')
    print("""
█   █ █▀ ▀█▀ ▄▀█ █▀█   █▀█ █▀▀ █▀ ▀█▀ ▄▀█ █ █ █▀█ ▄▀█ █▄ █ ▀█▀ █▀▀ █▀
█▄▄ █ ▄█  █  █▀█ █▀▄   █▀▄ ██▄ ▄█  █  █▀█ █▄█ █▀▄ █▀█ █ ▀█  █  ██▄ ▄█
\n""") 

    for restaurante in restaurantes:
        nome_restaurante = restaurante["Nome"]
        categoria = restaurante["Categoria"]
        ativo = restaurante["Ativo"]
        print(f"- {nome_restaurante} | {categoria} | {ativo}")

    input("Pressione ENTER para retonar ao menu principal")
    main()
    
def alterar_estado_restaurante():
    os.system("cls")
    print("""
▄▀█ █   ▀█▀ █▀▀ █▀█ ▄▀█ █▀█   █▀▀ █▀ ▀█▀ ▄▀█ █▀▄ █▀█   █▀█ █▀▀ █▀ ▀█▀ ▄▀█ █ █ █▀█ ▄▀█ █▄ █ ▀█▀ █▀▀
█▀█ █▄▄  █  ██▄ █▀▄ █▀█ █▀▄   ██▄ ▄█  █  █▀█ █▄▀ █▄█   █▀▄ ██▄ ▄█  █  █▀█ █▄█ █▀▄ █▀█ █ ▀█  █  ██▄
""")
    nome_restaurante = ("Digite o nome do restaurante que deseja alterar o estado")
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante["Nome"]:
            restaurante_encontrado = True
            restaurante["Ativo"] = not restaurante["Ativo"]
            mensagem = f"O restaurante {nome_restaurante} foi ativado com sucesso" if restaurante["Ativo"] else f"O restaurante {nome_restaurante} foi desativado com sucesso."
            print(mensagem)
    if not restaurante_encontrado:
        print("O restaurante digitado não foi encontrado!")

def escolha_de_opcao():
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alterar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        print("chegou no except")
        opcao_invalida()
        

def main():
    os.system("cls")
    exibir_nome_programa()
    exibir_opcoes()
    escolha_de_opcao()

if __name__ == "__main__":
    main()