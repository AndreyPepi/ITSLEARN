nome = input("Digite um nome: ")

if len(nome) < 5:
    print(f"O nome {nome} é curto.")
elif len(nome) >= 5 and len(nome) < 7:
    print(f"O nome {nome} é normal.")
elif len(nome) >= 7:
    print(f"O nome {nome} é grande.")