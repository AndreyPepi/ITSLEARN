# clientes = ["João", "Maria", "Carlos", "Ana", "Beatriz"]

# for i in clientes:
#     print(i)

# contador = 0

# while contador < 5:
#     print("Bem vindo ao buscante!")
#     contador += 1

# soma = 0
# valores = [10, 20, 30, 40, 50]

# for i in valores:
#     soma += i

# print(soma)

# projetos = ["website", "jogo", "análise de dados", None, "aplicativo móvel"]

# for i in projetos:
#     if i != None:
#         print(i)
#     else:
#         print("Projeto ausente")

# livros = ["1984", "Dom Casmurro", "O Pequeno Príncipe", "O Hobbit", "Orgulho e Preconceito"]
# for i in livros:
#     if i == "O Hobbit":
#         print("'O Hobbit' foi encontrado!")
#     else:
#         pass

# estoque = 5

# while estoque > 0:
#     if estoque > 0:
#         estoque -= 1
#         print(f"Venda realizada! o total remanescente é {estoque}")
#     else:
#         pass

# print("Estoque esgotado!")
        
# contador = 10

# while contador > 0:
#     if contador % 2 == 0:
#         print(f"Faltam apenas {contador} segundos - Não perca essa oportunidade!")
#     else:
#         print(f"A contagem continua: {contador} segundos restantes.")
#     contador -= 1

# print("Aproveite a promoção agora!")

# livros = [
#     {"nome": "1984", "estoque": 5},
#     {"nome": "Dom Casmurro", "estoque": 0},
#     {"nome": "O Pequeno Príncipe", "estoque": 3},
#     {"nome": "O Hobbit", "estoque": 1},
#     {"nome": "Orgulho e Preconceito", "estoque": 2}
# ]

# for i in livros:
#     if i["estoque"] == 0:
#         continue
#     print(f"Livro disponível: {i['nome']}")

login = input("Digite seu login para cadastro: ")
senha = input("Digite sua senha para cadastro: ")

while len(login) < 5 or len(senha) < 8:
    print("O login precisa ter pelo menos 5 caracteres!")
    login = input("Digite seu login para cadastro: ")
    print("A senha precisa ter pelo menos 8 caracteres!")
    senha = input("Digite sua senha para cadastro: ")
print("Login e senha cadastrados!")

#sei lá, não funfa mto