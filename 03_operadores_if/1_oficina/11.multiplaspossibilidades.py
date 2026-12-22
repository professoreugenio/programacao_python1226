media  = float(input("digite a média: "))
# >=7 aprovado
# >=5 recuperação
# reprovado
# ---------5----------7---------
#   reprov    recup     aprov
# se usar maior venha da direita p/ esquerda
# se usar menor venha da esquerda p/ direita
# 

print(f"Média do aluno: {media:.2f}")
print("Resultado da avaliação:")
if media>=7:
    print("Aprovado")
elif media>=5:
    print("recuperação")
else:
    print("Reprovado")

    # git add .  
    # git commit -m "03_operadores_if"
    # git push --set-upstream origin 03_operadores_if