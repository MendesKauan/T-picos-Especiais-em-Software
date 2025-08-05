quantidadeAlunos = int(input("Qual é o número de alunos nessa turma? \n Digite o número: "))

notas = []
i= 1

while i <= quantidadeAlunos:
    print("Qual é a nota do ", i, "° aluno?\n")
    notas.append(float(input("Digite sua resposta: ")))
    i+=1

media = sum(notas)/quantidadeAlunos      
print("media das notas: ", media)
print("\n")
print("maior nota: ", max(notas))
print("\n")
print("menor nota: ", min(notas))


