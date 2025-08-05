peso = float(input("digite seu peso: "))
altura = float(input("digite sua altura: "))

IMC = peso / (altura**2)

if IMC < 18.5:
    print("Abaixo do peso. \nSeu IM")

elif IMC >= 18.5 and IMC <= 24.9:
    print("Normal") 

else:
    print("acima do peso")