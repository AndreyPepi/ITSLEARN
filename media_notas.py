notas = input("Digite as notas dos alunos: ").split(", ")
soma_notas = 0.0

for i in notas:
    soma_notas += float(i)

media = soma_notas / len(notas)
print(f"{media:.2f}")