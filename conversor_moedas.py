import requests

requisicao = requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL")
requisicao = requisicao.json()

valor_dolar = float(requisicao["USDBRL"]["bid"])
valor_euro = float(requisicao["EURBRL"]["bid"])
valor_bitcoin = float(requisicao["BTCBRL"]["bid"])

valor_digitado = float(input("Digite um valor para ser convertido: "))

valor_convertido_em_dolar = valor_digitado * valor_dolar
valor_convertido_em_euro = valor_digitado * valor_euro
valor_convertido_em_bitcoin = valor_digitado * valor_bitcoin

print(f"O valor {valor_digitado} em Dólar é USD {valor_convertido_em_dolar:.2f}")
print(f"O valor {valor_digitado} em Euros é EUR {valor_convertido_em_euro:.2f}")
print(f"O valor {valor_digitado} em Bitcoin é BTC {valor_convertido_em_bitcoin:.2f}")