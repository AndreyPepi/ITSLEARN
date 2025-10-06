import os, random
def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
limpar_terminal()

print("=" * 45)
print("{:^45}".format("Boas-vindas ao jogo do número secreto!"))
print("=" * 45)

numero_secreto = int(random.randint(1, 1000))
chute = ""
print (numero_secreto)

while chute != numero_secreto:
    chute = input("Digite um número (1-1000) para adivinhar o número secreto:")
    chute = int(chute)
    limpar_terminal()
    if chute > numero_secreto:
        print (f"O número secreto é menor que {chute}!")
    else:
        print (f"O número secreto é maior que {chute}")

print("Parabéns, você adivinhou o número secreto!")