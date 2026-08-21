# Faça um programa que calcule o aumento de um salário. Ele deve 
# solicitar o valor do salário e a porcentagem do aumento. Exiba o valor do aumento 
# e do novo salário.

salario = int(input("Valor do salário"))
porcentagem = int(input("Porcentagem do aumento"))
soma = salario*porcentagem/100
print(f"Valor aumentado R${int(soma)}")
