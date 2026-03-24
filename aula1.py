# Desafio salário
# Entradas de Dados

nome = input(" Digite seu nome: ")
idade = int(input(" Digite sua Idade: "))
endereco = input(" Digite seu endereco:")
estado_civil = input("Digite seu estado civil:")
escolaridade = input("Digite sua escorlaridade:")
salario1 = float(input("Digite quanto voce ganhouno 1 mês:"))
salario2 = float(input("Digite quanto voce ganhouno 2 mês:"))
salario3 = float(input("Digite quanto voce ganhouno 3 mês:"))

# Processamento 

salario_medio = (salario1 + salario2 + salario3) / 3 

# # Saída de dados 
print("Dados digitados: ")
print(f'Nome = {nome}')
print(f'Idade = {idade}')
print(f'Endereco = {endereco}')
print(f'Estado_civil = {estado_civil}')
print(f'Escolaridade = {escolaridade}')
print(f'Salário 1 = {salario1:.2f}')
print(f'Salário 2 = {salario2:.2f}')
print(f'Salário 3 = {salario3:.2f}')
print(f'Média Salarial = {salario_medio:.2f}')


print(f'Nome = {nome} \nIdade = {idade} \Endereco = {endereco} \nEstado Civil = {estado_civil} \nEscolaridade = {escolaridade} \nSalario 1 = {salario1:.2f} \nSalario 2 = {salario2:.2f} \nSalario 3 = {salario3:.2f} \nMedia Salarial = {salario_medio}')


