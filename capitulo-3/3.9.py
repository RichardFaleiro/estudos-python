# Escreva um programa que leia a quantidade de dias, horas, minutos 
# e segundos do usuário. Calcule o total em segundos.

dias = int(input("Digite o número de dias"))
horas = int(input("Digite o número de horas"))
minutos = int(input("digite o valor de minutos"))
segundos = int(input("Digite o valor de segundos"))
somad = dias * 86400
somah = horas * 3600 
somas = minutos * 60
somatotal = somad + somah + somas + segundos
print(f" O valor total em segundos é de: {somatotal}s")
