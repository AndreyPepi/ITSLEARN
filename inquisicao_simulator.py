import random

palavras_forca = [
    "abacaxi", "abelha", "abismo", "acampamento", "acelera", "acolher", "acrobata", "afogado", "agulha", "alicate",
    "almofada", "amarelo", "amizade", "amuleto", "aniversario", "apanhar", "apetite", "aprender", "aracnideo", "arcoiris",
    "areia", "armadilha", "armazem", "arranha", "astronauta", "atlantico", "atualizar", "aumentar", "aventureiro", "azulejo",
    "baleia", "bambu", "banquete", "barulho", "bateria", "batom", "bicicleta", "bigorna", "bilhete", "borboleta",
    "brinquedo", "broto", "bruxaria", "buzina", "cabide", "cachoeira", "cadeado", "cafeteira", "caixote", "caldeirao",
    "camiseta", "camuflagem", "canivete", "cantina", "capivara", "caracol", "caranguejo", "caravana", "carrossel", "cascata",
    "castelo", "caverna", "cebola", "cegonha", "celular", "cenoura", "chaveiro", "chiclete", "chuveiro", "cogumelo",
    "colmeia", "coluna", "computador", "concha", "congelar", "constelacao", "contador", "cordeiro", "coruja", "cristal",
    "crocodilo", "cruzeiro", "cuia", "curiosidade", "dente", "desenho", "deserto", "diamante", "dinossauro", "disfarce",
    "disquete", "dragao", "duende", "eco", "elastico", "elefante", "embarcacao", "enigma", "enxame", "escorregador"
]

estagios = [
    # 0 - sem erros
    r"""
  _______
 |/      |
 |
 |
 |
 |
 |
_|___
""",
    # 1
    r"""
  _______
 |/      |
 |     (>_<)
 |
 |
 |
 |
_|___
""",
    # 2
    r"""
  _______
 |/      |
 |     (>_<)
 |       |
 |       |
 |
 |
_|___
""",
    # 3
    r"""
  _______
 |/      |
 |     (>_<)
 |      \|
 |       |
 |
 |
_|___
""",
    # 4
    r"""
  _______
 |/      |
 |     (>_<)
 |      \|/
 |       |
 |
 |
_|___
""",
    # 5
    r"""
  _______
 |/      |
 |     (>_<)
 |      \|/
 |       |
 |      /
 |
_|___
""",
    # 6 - enforcado completo
    r"""
  _______
 |/      |
 |     (′⌒`)
 |      \|/
 |       |
 |      / \
 |
_|___
"""
]

erros = 0
palavra_secreta = random.choice(palavras_forca)
letras_descobertas = ["_"] * len(palavra_secreta)

while erros < len(estagios) - 1 and "_" in letras_descobertas:
    print(estagios[erros])
    print("Palavra: " + " ".join(letras_descobertas))
    
    letra = input("Digite uma letra: ").lower()

    if letra in palavra_secreta:
        for i, char in enumerate(palavra_secreta):
            if char == letra:
                letras_descobertas[i] = letra
    else:
        erros += 1

if "_" not in letras_descobertas:
    print("Parabéns! Você ganhou!")
else:
    print(estagios[erros])
    print(f"Você perdeu! A palavra era: {palavra_secreta}")