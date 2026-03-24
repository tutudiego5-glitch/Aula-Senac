# idade = 20
# salario = 5800.50
# genero = 'F'
# nome = 'Maria Silva' 

# print('A funcionária', nome, 'tem', idade, 'anos e recebe um salário de R$', salario)
# print('A funcionária {} tem {} anos e recebe um salário de R$ {:.2f}'.format(nome, idade, salario))
# print(f'A funcionária {nome} tem {idade} anos e recebe um salário de R$ {salario:.2f}')


# entrada como texto
nome = input("imforme seu nome: ")

# convenção para inteiro (int)
idade = int(input("qual sua idade: "))

# convenção para decimal (float)
altura = float(input("qual sua altura: "))

print(f"voce si chama {nome} tem {idade} anos e mede {altura:.2f}")

peso = float(input('qual o seu peso? '))
ltura = float(input('qual sua altura? '))

imc = peso / altura**2
print(f'o imc e: {imc:.2f}')

precoUnit = float(input("preço unitario: "))
qtdecomprada = int(input("quantidade: "))
dinheirorec = float(input("valor recebido: "))
troco = dinheirorec - (qtdecomprada * precoUnit)
print(f"troco = R$ {troco:.2f}")

nota = float(input('Digite a nota:'))

if nota <= 4:
    print('Reprovado')
elif nota <= 6:
    print('Recuperação')
else:
    print('Aprovado')
    
