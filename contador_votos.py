votos = ["Cachorro","Gato","Peixe","Peixe","Gato","Gato","Gato","Gato","Cachorro","Cachorro"]

contador_votos = {}

for i in votos:
    if i in contador_votos:
        contador_votos[i] += 1
    else:
        contador_votos[i] = 1

print(contador_votos)