valor_saque = int(input("Digite o valor que deseja sacar: "))

notas_100 = 0
notas_50 = 0
notas_20 = 0
notas_10 = 0

notas_100 = valor_saque // 100
valor_saque = valor_saque % 100

notas_50 = valor_saque // 50
valor_saque = valor_saque % 50

notas_20 = valor_saque // 20
valor_saque = valor_saque % 20

notas_10 = valor_saque // 10
valor_saque = valor_saque % 10

print("Você receberá:")

if notas_100 > 0:
    print(f"{notas_100} nota(s) de R$ 100")

if notas_50 > 0:
    print(f"{notas_50} nota(s) de R$ 50")

if notas_20 > 0:
    print(f"{notas_20} nota(s) de R$ 20")

if notas_10 > 0:
    print(f"{notas_10} nota(s) de R$ 10")