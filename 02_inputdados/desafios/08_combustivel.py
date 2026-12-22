veiculo = input("Veículo: ")
distancia = float(input("Distância em km: "))
litros = float(input("Litros consumidos: "))
preco = float(input("Preço por litro: "))

consumo = distancia / litros
custo_total = litros * preco
custo_km = custo_total / distancia

print("RELATÓRIO DE CONSUMO")
print(f"Veículo: {veiculo}")
print(f"Distância: {distancia:.2f} km")
print(f"Combustível: {litros:.2f} L")
print(f"Consumo médio: {consumo:.2f} km/L")
print(f"Custo total: R$ {custo_total:.2f}")
print(f"Custo por km: R$ {custo_km:.2f}")