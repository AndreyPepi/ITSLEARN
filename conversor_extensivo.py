unidades = {
    0: "zero", 1: "um", 2: "dois", 3: "três", 4: "quatro",
    5: "cinco", 6: "seis", 7: "sete", 8: "oito", 9: "nove"
}

dezenas_especiais = {
    10: "dez", 11: "onze", 12: "doze", 13: "treze", 14: "quatorze",
    15: "quinze", 16: "dezesseis", 17: "dezessete", 18: "dezoito", 19: "dezenove"
}

dezenas = {
    20: "vinte", 30: "trinta", 40: "quarenta", 50: "cinquenta",
    60: "sessenta", 70: "setenta", 80: "oitenta", 90: "noventa"
}

centenas = {
    100: "cem", 200: "duzentos", 300: "trezentos", 400: "quatrocentos",
    500: "quinhentos", 600: "seiscentos", 700: "setecentos",
    800: "oitocentos", 900: "novecentos"
}

numero = int(input("Digite um número entre 0 e 9999: "))
numero_extenso = ""

milhar = numero // 1000
resto = numero % 1000

if milhar > 0:
    numero_extenso += unidades[milhar] + " mil"
    if resto > 0:
        numero_extenso += " e "

centena = resto // 100
resto = resto % 100

if centena > 0:
    if centena == 1 and resto == 0:
        numero_extenso += "cem"
    else:
        numero_extenso += centenas.get(centena * 100, unidades[centena] + "centos")
    if resto > 0:
        numero_extenso += " e "

if resto > 0:
    if resto < 10:
        numero_extenso += unidades[resto]
    elif 10 <= resto < 20:
        numero_extenso += dezenas_especiais[resto]
    else:
        dezena = resto // 10 * 10
        unidade = resto % 10
        numero_extenso += dezenas[dezena]
        if unidade > 0:
            numero_extenso += " e " + unidades[unidade]

print(f"O número {numero} por extenso é: {numero_extenso}.")
