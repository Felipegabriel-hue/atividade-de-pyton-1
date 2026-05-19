peso = float(input(" Digite seu peso: "))
altura = float(input(" Digite sua altura: ") )
imc = peso /(altura**2)
if imc<18.5:
    print("Voce esta abaixo do peso")
elif imc <= 24.9:
    print("Seu peso esta normal")
else :
    print ("voce esta em sobrepeso")