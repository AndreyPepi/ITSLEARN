import matplotlib.pyplot as plt

estudantes = ["João", "Maria", "José"]
notas = [8.5, 9, 6.5]

plt.bar(estudantes, notas)  # gráfico de barras
plt.title("Notas dos Estudantes")
plt.xlabel("Estudantes")
plt.ylabel("Notas")
plt.show()

plt.bar(x = estudantes, height = notas)