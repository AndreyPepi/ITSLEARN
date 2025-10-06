class carro:
    def __init__(self, nome):
        self.nome = nome

    def acelerar(self):
        print(f"O carro {self.nome} está acelerando!")

    
fusca = carro("Fusca")
print(fusca.nome)
fusca.acelerar()

celta = carro("Celta")
print(celta.nome)
celta.acelerar()
