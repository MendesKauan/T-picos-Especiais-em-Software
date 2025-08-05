nota = float(input("Digite a nota do aluno: "))
frequencia = float(input("Digite a frequência do aluno em %: "))

if nota >= 6 and frequencia >= 75.0:
    print("O aluno foi APROVADO!")
elif nota < 6.:
    print("O aluno foi REPROVADO por nota. (Nota inferior a 6.0)")
else:
    print("O aluno foi REPROVADO por frequência. (Frequência inferior a 75%)")


#1. Por que o uso do operador lógico and é necessário nessa situação?
# Resposta: Pois nós colocamos dois argumentos para o IF validar, e o and nos concede essa opção obrigando os dois argumentos serem verdadeiros para seguir com a logica de dentro (proxima etapa)

#2. O que aconteceria se fosse usado or no lugar de and?
# Resposta: Ele aceitaria um dos argumentos OU o outro. Ou seja, se um dos dois argumentos forem verdadeiros ele já seguiria com a proxima etapa 