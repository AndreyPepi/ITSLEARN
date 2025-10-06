#Se idade for maior que 18 e possuir documento -> entra no paraguai pra comprar muamba, se não, não entra
import os

idade = int(input("Qual a sua idade?"))
posse_identidade = input("Você possui identidade?")

if idade >= 18 and posse_identidade == "sim":
    os.system("cls")
    print("Entrada no Paraguai liberada para compra de muamba!")
else:
    os.system("cls")
    print("Sai fora vagabundo.")