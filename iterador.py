numero_atual = 0
numero_anterior = 0
soma = 0
while numero_atual < 10:
    soma = numero_anterior + numero_atual
    print (f"O número atual é: '{numero_atual}', o número anterior é: '{numero_anterior}' a soma é: '{soma}'.")
    numero_atual = numero_atual + 1
    numero_anterior = numero_atual - 1
