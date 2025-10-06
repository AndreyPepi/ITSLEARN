from datetime import datetime

ano_nascimento = int((input("Digite seu ano de nascimento:")))
ano_atual = datetime.now().year
idade = ano_atual - ano_nascimento

if idade > 1:
    pluralidade_ano = "anos"
else:
    pluralidade_ano = "ano"

print(f"Você tem {idade} {pluralidade_ano}")