import os
def limpar_terminal():
    os.system("cls")

limpar_terminal()
pessoa = {
"nome":"ana",
"idade":"20",
"cidade":"curitiba"
}

print("nome", pessoa["nome"])
print("idade", pessoa["idade"])
print("cidade", pessoa["cidade"])