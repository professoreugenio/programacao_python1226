saldo = 1500
saque = float(input("Valor para saque: ".replace(".",",")))
saldoatual = saldo - saque
if saque<=saldo:
    print(f"Saque de R$ {saque:.2f}")
    print(f"Realizado com sucesso!")
    print(f"Saldo atual R$ {saldoatual:.2f}")
else:
    print(f"Saque R$ {saque:.2f} não autorizado!".replace(".",","))
    print(f"Salso atual: R$ {saldo:.2f}")
    print(f"Saldo insuficiente")
    