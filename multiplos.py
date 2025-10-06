valor_inicial = int(input("Digite um valor inicial: "))
valor_final = int(input("Digite um valor final: "))
multiplo = int(input("Digite o múltiplo: "))

while valor_inicial <= valor_final:
    if valor_inicial % multiplo == 0:
        print (f"O número {valor_inicial} é múltiplo de {multiplo}.")
    valor_inicial = valor_inicial + 1
    
# ok, esse foi foda