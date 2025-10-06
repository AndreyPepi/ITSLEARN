def multiplica(*args):
    resultado = 0
    for i in args:
        resultado *= i
    print(resultado)

multiplica(input("Digite valores para a soma: "))
