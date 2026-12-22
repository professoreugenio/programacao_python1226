nome = input("Nome: ")
renda = float(input("Renda mensal: "))
renda_adicional = float(input("Renda adicional: "))

aluguel = float(input("Aluguel: "))
alimentacao = float(input("Alimentação: "))
transporte = float(input("Transporte: "))

receita = renda + renda_adicional

despesas = aluguel
despesas += alimentacao
despesas += transporte

saldo = receita - despesas
percentual = despesas / receita * 100

print("PLANEJAMENTO FINANCEIRO")
print(f"Nome: {nome}")
print("-"*40)
print(f"Receita total: R$ {receita:.2f}")
print(f"Despesas totais: R$ {despesas:.2f}")
print("-"*40)
print(f"Saldo: R$ {saldo:.2f}")
print(f"Comprometimento da renda: {percentual:.2f}%")