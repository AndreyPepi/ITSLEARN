barra = "[□□□□□□□□□□]"

valor = int(input("Digite um valor entre 0 e 100: "))

if valor <= 10:
    barra = "[■□□□□□□□□□□]"
if valor >= 11 and valor <= 20:
    barra = "[■■□□□□□□□□□]"
if valor >= 21 and valor <= 30:
    barra = "[■■■□□□□□□□□]"
if valor >= 31 and valor <= 40:
    barra = "[■■■■□□□□□□□]"
if valor >= 41 and valor <= 50:
    barra = "[■■■■■□□□□□□]"
if valor >= 51 and valor <= 60:
    barra = "[■■■■■■□□□□□]"
if valor >= 61 and valor <= 70:
    barra = "[■■■■■■■□□□□]"
if valor >= 71 and valor <= 80:
    barra = "[■■■■■■■■□□□]"
if valor >= 81 and valor <= 90:
    barra = "[■■■■■■■■■□□]"
if valor >= 91 and valor <= 99:
    barra = "[■■■■■■■■■■□]"
if valor > 99:
    barra = "[■■■■■■■■■■■]"

print(barra)