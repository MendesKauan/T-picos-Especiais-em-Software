produtos = []
precos = []

for i in range(1,4):
  produto = input("nome do prududo: ")
  produtos.append(produto)

  preco = float(input("preço do produto: "))
  precos.append(preco)

total = 0

for preco in precos: 
  total = total + preco

if total > 100:
  tota_desconto = total - (total*10/100)

print("valor total da compra: ", tota_desconto)