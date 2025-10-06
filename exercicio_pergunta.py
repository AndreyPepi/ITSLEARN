import os, time
def limpar_terminal():
    os.system("cls")

perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?\n',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?\n',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?\n',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]

for i in perguntas:
    limpar_terminal()
    resposta = input(i["Pergunta"])
    if resposta != i["Resposta"]:
        print("errou cabaço")
    else:
        print("acertou miseravi")
    time.sleep(1.5)