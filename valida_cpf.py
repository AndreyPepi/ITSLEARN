#será utilizado como multiplicador do cálculo do primeiro dígito
contador_regressivo_1 = 10 
#soma base usada na soma dos 9 primeiros digitos após a multiplicação
soma_multiplicacao = 0 

#Manda o input pro usuário digitar o CPF. O usuário poderá digitar o CPF sem os separadores, ou com, contanto que no final, fiquem 11 caracteres no total.
#Há print de erros caso o usuário seja burro
while True:
    CPF = input("Digite um CPF: ").replace(".", "").replace("-", "")
    if CPF.isdigit() and len(CPF) == 11:
        break
    else:
        print("CPF Inválido! Tente novamente.")

#Para cada indice dentro dos 9 primeiros dígitos, irá acrescentar à variável "soma_multiplicação" o resultado da multiplicação do valor inteiro do indice pelo valor atual do contador
for i in CPF[:9]:
    soma_multiplicacao = soma_multiplicacao + (contador_regressivo_1 * int(i))
    contador_regressivo_1 -= 1

#multiplica por 10, seguindo o algoritmo...
soma_multiplicacao = soma_multiplicacao * 10

#coleta o valor do resto da divisão do valor da soma da multiplicação por 11
primeiro_digito = soma_multiplicacao % 11

#verifica se o primeiro dígito é maior que 9, caso seja, torna o primeiro digito como 0. Caso não seja, retorna ele mesmo.
if primeiro_digito > 9:
    primeiro_digito = 0
else:
    pass

#segundo contador regressivo usado na multiplicação do segundo dígito.
contador_regressivo_2 = 11
##soma base usada na soma dos 10 primeiros digitos após a multiplicação
soma_multiplicacao_2 = 0

#Para cada indice dentro dos 10 primeiros dígitos, irá acrescentar à variável "soma_multiplicação_2" o resultado da multiplicação do valor inteiro do indice pelo valor atual do contador
for i in CPF[:10]:
    soma_multiplicacao_2 = soma_multiplicacao_2 + (contador_regressivo_2 * int(i))
    contador_regressivo_2 -= 1

#multiplicao o resultado por 10 novamente
soma_multiplicacao_2 = soma_multiplicacao_2 * 10

#Coleta o resto para calcular o segundo digito
segundo_digito = soma_multiplicacao_2 % 11

#verifica se o segundo dígito é maior que 9, caso seja, retorna o segundo digito como 0. Caso não seja, retorna ele mesmo.
if segundo_digito > 9:
    segundo_digito = 0
else:
    pass

print(f"O primeiro dígito do CPF é {primeiro_digito}!")
print(f"O segundo dígito do CPF é {segundo_digito}!")