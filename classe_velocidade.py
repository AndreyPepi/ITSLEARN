import os
def limpar_terminal():
    os.system("cls")
    
limpar_terminal()

class Carro:
    def __init__(self, modelo, velocidade):
        self.modelo = modelo
        self.velocidade = velocidade

    def aumentar_velocidade(self, acrescimo):
        self.velocidade = self.velocidade + acrescimo
    
    def reduzir_velocidade(self, descrescimo):
        self.velocidade = self.velocidade - descrescimo

    def exibir_velocidade(self):
        print(f"A velocidade do {self.modelo} é {self.velocidade}")

Corsa = Carro("Corsa", 50)
Uno = Carro("Uno", 200)

Corsa.reduzir_velocidade(20)
Uno.aumentar_velocidade(75)

Corsa.exibir_velocidade()
Uno.exibir_velocidade()