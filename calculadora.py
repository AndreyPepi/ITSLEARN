primeiro_valor = int(input("Digite o primeiro valor: "))
segundo_valor = int(input("Digite o segundo valor: "))
operador_escolhido = input("Digite o operador:")

if operador_escolhido == "+":
    print(primeiro_valor + segundo_valor)
elif operador_escolhido == "*":
    print(primeiro_valor * segundo_valor)
elif operador_escolhido == "/":
    print(primeiro_valor / segundo_valor)
elif operador_escolhido == "-":
    print(primeiro_valor - segundo_valor)