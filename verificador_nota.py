import os
def limpar_terminal():
    os.system('cls')
limpar_terminal()

nota = int(input("Digite uma nota entre 0 e 10: "))

if nota <= 4:
    print(f"A nota ({nota}) é ruim.")
elif nota > 4 and nota <= 6:
    print(f"A nota ({nota}) é regular.")
elif nota > 6 and nota < 8:
    print(f"A nota ({nota}) é boa.")
elif nota >= 8:
    print(f"A nota é excelente.")