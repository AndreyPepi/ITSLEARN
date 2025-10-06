escolha = "Selecione um menu: "
menu = input(f"{escolha:*^15}")

celsius = float(input("Digite uma temperatura em graus celsius:"))

fahrenheit = ((celsius * 9 / 5) + 32) 
print (f"A temperatura convertida é {fahrenheit} graus Fahrenheit.")