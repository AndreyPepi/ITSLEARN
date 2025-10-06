numero_escolhido = int(input("Digite um número inteiro entre 1 e 10:"))
contador = 0

while numero_escolhido < 1 or numero_escolhido > 10:
    print("______________________________________")
    print("Eu disse um número entre 1 e 10.")
    numero_escolhido = int(input("Digite um número inteiro entre 1 e 10:"))
    print("______________________________________")
else:
    pass

while contador < 10:
    print (f"{numero_escolhido} x {contador + 1} = {numero_escolhido * (contador + 1)}")
    contador = contador + 1