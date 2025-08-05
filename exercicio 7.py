numeroTabuada = int(input("Qual número você gostaria de saber a tabuada? \n Digite o número: "))
intervalo = int(input("Qual intervalo você quer: "))

tabuada = [(numeroTabuada*1)]

for i in range(1, intervalo):
    tabuada.append(numeroTabuada * (i+1))

print(tabuada)