palavra = input("Digite a palavra para saber se ela é um palíndromo: ")

palavra_invertida = palavra[::-1]

if palavra == palavra_invertida:
    print("a palavra ",palavra," é um palíndromo")
else:
  print("a palavra ",palavra," não é um palíndromo")    