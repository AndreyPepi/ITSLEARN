import random, json
senha = ""
contador_caracteres = 0
contador_senhas = 0

senhas = []

while contador_senhas < 50:
    while contador_caracteres < 12:
        senha = senha + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*_+-=;:")
        contador_caracteres = contador_caracteres + 1
    senhas.append(senha)
    contador_senhas = contador_senhas + 1
    senha = ""
    contador_caracteres = 0

with open("senhas.json", "w") as f:
    json.dump(senhas, f)

print(senhas)
