import os
def limpar_terminal():
    os.system('cls')

limpar_terminal()
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    limpar_terminal()
    print("Abaixo do peso")
elif imc > 18.5 and imc < 24.9:
    limpar_terminal()
    print("Peso adequado")
elif imc > 25:
    limpar_terminal()
    print("Acima do peso")

if imc > 25 and imc < 29.9:
    print("Sobrepeso")
elif imc > 30.0 and imc < 34.9:
    print("Obesidade grau I")
elif imc > 35 and imc < 39.9:
    print("Obesidade grau II")
elif imc > 40:
    print("Obesidade grau III")