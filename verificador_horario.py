hora_input = int(input("Digite o horário atual: "))

if hora_input >= 0 and hora_input <= 11:
    print("Bom dia!")
elif hora_input > 11 and hora_input <= 17:
    print("Boa tarde!")
elif hora_input > 17 and hora_input <= 23:
    print("Boa noite!")
