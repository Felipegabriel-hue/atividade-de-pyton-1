nota1 = int(input (" Digite sua primeira nota: "))
nota2 = int(input (" Digite sua segunda nota: "))

media = ( nota1 + nota2)/2

if media >=7:
    print("Situacao: aprovado")
elif  5.0 <= media <= 6.9:
    print(" Situacao: recuperacao")
else:
    print( " Situacao: reprovado ")
    