# monte o algorítimo para retornar true ou false
# se aluno aprovado om média acima de 7
# e frequencia acima ou igual a75
# use input para informar a média e a 
# frequência
# monte o print para retorno das informações

media = float(input("Digite a média do aluno: ")) 
frequencia = float(input("Digite a frequeência do aluno %: ")) 

teste = media >=7 and frequencia >=75
# teste = True and True o resultdado é True
# teste  = False and True o result: False

print(f"Média do aluno: {media}")
print(f"Frequencia do aluno: {frequencia}")
print(f"Aluno aprovado por média e frequência? {teste}")

