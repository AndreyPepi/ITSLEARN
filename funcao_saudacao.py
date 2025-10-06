import os, string
def limpar_terminal():
    os.system("cls")
limpar_terminal()


# def saudacao(nome):
#     print(f"Bom dia, {nome}!")
# saudacao("Garibaldo")


# def soma(valor1, valor2):
#     print(valor1 + valor2)
# soma(10, 5)


# def par_ou_impar(numero):
#     if numero % 2 == 0:
#         print(f"O número {numero} é par!")
#     else:
#         print(f"O número {numero} é impar!")
# par_ou_impar(9)


# def area_retangulo(valor1, valor2):
#     resultado = valor1 * valor2
#     print(f"O valor da área do retângulo é {resultado} cm")
# area_retangulo(10, 10)


# def fatorial(valor_input):
#     contador = valor_input - 1
#     while contador > 0:
#         valor_input = valor_input + contador
#         contador -= 1
#     print("broken")
# fatorial(10)

# def inverter(palavra):
#     palavra_fatiada = list(palavra)
#     palavra_fatiada.reverse()
#     palavra_reversa = "".join(palavra_fatiada)
#     print(palavra_reversa)
    
# inverter(input("Digite uma palavra: ")) 

def maior_numero(numero1, numero2, numero3):
    lista_numeros = [numero1, numero2, numero3]
    maior_numero = 0
    for i in lista_numeros:
        if i > maior_numero:
            maior_numero = i
        else:
            pass
    limpar_terminal()
    print(f"O maior número é: {maior_numero}")

primeiro_numero = int(input("Digite o primeiro número: "))
limpar_terminal()
segundo_numero = int(input("Digite o segundo número: "))
limpar_terminal()
terceiro_numero = int(input("Digite o terceiro número: "))
maior_numero(primeiro_numero, segundo_numero, terceiro_numero)
