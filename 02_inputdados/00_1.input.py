nome = input("Digite um nome: ")

valor = float(input(f"{nome} digite um valor: "))
quantidade = int(input(f"{nome} digite uma quantidade: "))

total = valor * quantidade
print(f"Valor digitado: R$ {valor:.2f}".replace(".",","))
print(f"quantidade: {quantidade}")
print(f"Saldo total: {total:.2f}".replace(".",","))