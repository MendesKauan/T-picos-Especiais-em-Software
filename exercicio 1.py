nome = input("nome do aluno: ")

notas = []

cont = 1

while cont <= 2: 
    nota = float(input("qual é sua nota: "))
    notas.append(nota)
    cont += 1

for nota in notas:
    soma = nota + nota

media = soma/2

if media < 6: 
    print("Sua media: ", media, "\n reprovado")
else:
    print("Sua media: ", media, "\n aprovado")

