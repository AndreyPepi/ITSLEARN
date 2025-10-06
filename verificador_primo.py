valor_escolhido = int(input("Digite um número: "))

if valor_escolhido <= 1:
    print("O número não é primo.")
else:
    primo = True
    for i in range(2, int(valor_escolhido ** 0.5) + 1):
        if valor_escolhido % i == 0:
            eh_primo = False
            break

    if primo:
        print("O número é primo.")
    else:
        print("O número não é primo.")

# paioso