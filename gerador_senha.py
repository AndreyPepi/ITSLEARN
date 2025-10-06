import random
import string
import os
quantidade_caracteres = int(input("Digite a quantidade de caracteres para a senha: "))
senha = ""

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

letras_minusculas = list(string.ascii_lowercase)  # ['a', 'b', ..., 'z']
letras_maiusculas = list(string.ascii_uppercase)  # ['A', 'B', ..., 'Z']
digitos = list(string.digits)                     # ['0', '1', ..., '9']
caracteres_especiais = list("!@#$%^&*()-_=+[]{};:'\",.<>?/|\\`~")

# Lista completa para senhas:
todos_caracteres = letras_minusculas + letras_maiusculas + digitos + caracteres_especiais

quantidade_caracteres_senha = 0

while quantidade_caracteres_senha < quantidade_caracteres:
    senha += random.choice(todos_caracteres)
    quantidade_caracteres_senha += 1

limpar_terminal()
print("Senha gerada:", senha)
