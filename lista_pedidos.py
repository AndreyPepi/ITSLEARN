pedidos_feitos = input("Digite o pedido do cliente (separado por vírgula): ").split(", ")
pedidos_feitos.pop()
print(f"Pedidos finais: {pedidos_feitos}")