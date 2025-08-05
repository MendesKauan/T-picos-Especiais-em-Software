idade = input("qual é sua idade? ")

if idade > 0 and idade <= 12:
    print("Você é uma criança")
elif idade > 12 and idade <= 17:
    print("Você é um Adolescente")
elif idade > 18 and idade <= 59:
    print("Você é um Adulto")
else:
    print("você é um idoso")