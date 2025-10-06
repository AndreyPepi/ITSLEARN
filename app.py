from restaurante1 import Restaurante

restaurante_praca = Restaurante("Praça", "Gourmet")
restaurante_mexicano = Restaurante("Mexican Food", "Mexicano")
restaurante_japones = Restaurante("Japa cama", "Japonês")

def main():
    Restaurante.listar_restaurantes()

if __name__ == "__main__":
    main()