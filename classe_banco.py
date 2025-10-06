import os
def limpar_terminal():
    os.system("cls")
    
limpar_terminal()
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor_deposito):
        self.valor_deposito = valor_deposito
        self.saldo = self.saldo + valor_deposito
    
    def sacar(self, valor_saque):
        self.valor_saque = valor_saque
        self.saldo = self.saldo - valor_saque

    def mostrar_saldo(self):
        print(f"O saldo de {self.titular} é de R$ {self.saldo}")

Jeromel = ContaBancaria("Jeromel", 200)
Jeromel.mostrar_saldo()
Stenislau = ContaBancaria("Stenislau", 1000)
Stenislau.mostrar_saldo()

Jeromel.sacar(50)
Stenislau.sacar(200)
print()
Jeromel.mostrar_saldo()
Stenislau.mostrar_saldo()

Jeromel.depositar(100)
Stenislau.depositar(400)

print()
Jeromel.mostrar_saldo()
Stenislau.mostrar_saldo()