import os, random

def limpar_terminal():
    os.system("cls")

limpar_terminal()

escolha_user = input("""
Pedra
Papel
Tesoura                                                              

Escolha:  """).lower()

opcoes = ["pedra","papel","tesoura"]
escolha_bot = random.choice(opcoes)

if escolha_user not in opcoes:
    print("Joga direito!")

limpar_terminal()

if escolha_user == escolha_bot:
    print("O jogo empatou!")
elif escolha_user == "pedra" and escolha_bot == "tesoura":
    print(f"Você venceu! O bot escolheu {escolha_bot}") 
elif escolha_user == "papel" and escolha_bot == "pedra":
    print(f"Você venceu! O bot escolheu {escolha_bot}")     
elif escolha_user == "tesoura" and escolha_bot == "papel":
    print(f"Você venceu! O bot escolheu {escolha_bot}") 
else:
    print(f"Você perdeu! O bot escolheu {escolha_bot}")