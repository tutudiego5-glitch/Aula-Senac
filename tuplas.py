# #tuplas
# nomes = ('Ana', 'Maria', 'João', 'Pedro')
# print(f'O primeiro cliente cadastrado foi: {nomes[0]}')
# print(f'O segundo cliente cadastrado foi: {nomes[1]}')
# print(f'O terceiro cliente cadastrado foi: {nomes[2]}')
# print(f'O quarto cliente cadastrado foi: {nomes[3]}')

# for contador,nome in enumerate(nomes):
#     print(f'O {contador+1}° cliente cadastrado foi: {nome}')

#Exemplo 2
#entrada de dados
# nome = input('Digite o nome do cliente:')
# idade = int(input('Digite a idade do cliente:'))
# cidade = input('Digite a cidade do cliente:')

# #2. criar tuplapra armazenar os dados do cliente
# cliente = (nome,idade,cidade)

# #3. Exibir cadastro
# print('=== Cadastro do Cliente ===')
# print(f'Nome: {cliente[0]}')
# print(f'Idade: {cliente[1]}')
# print(f'Cidade: {cliente[2]}')

# #exemplo 3 
# print('===Sistema de Login===')
# cadastro=('admin','admin123')

# print('Tela de Login')
# usuario = input('Digite o usuário: ')
# senha = input('Digite a senha: ')

# if usuario == cadastro[0] and senha == cadastro[1]:
#     print('Login autorizado')
# else:
#     print('Login não autorizado')    

# nome = 'João'
# idade = 21
# profissao = 'Dev Sistemas'
# print(f'O cliente {nome} tem {idade} anos e trabalha como {profissao}')

# #tuplas: são coleções de itens ordenadas por indice númerico. Elas são imútaveis.
# cliente = ('João',21,'Dev Sistemas','solteiro','119.668.217-86','98342-4332')
# print(f'O cliente {cliente[0]} tem {cliente[1]} anos e trabalha como {cliente[2]}. estado civil: {cliente[3]} possui CPF de nº {cliente[4]} e contato {cliente[5]}')

# #exemplo 2 
# nome = input ('Digite o nome do cliente:')
# idade = int(input('Digite a idade do cliente: '))
# telefone = input('Digite o telefone do cliente:')
# cliente = (nome, idade, telefone)
# print(f'O cliente {cliente[0]} tem {cliente[1]} anos e seu telefone é {cliente[2]}')

#exemplo 3 
# import getpass
# cadastro = ('admin','admin123')
# print(10*'=','🔒Tela de Login🔒',10*'=')
# usuario = input('Digite o usúario:')
# senha = getpass.getpass('Digite a senha:')

# if usuario == cadastro[0] and senha == cadastro[1]:      
#     print('Login Autorizado 🔒')
# else:
#     print('Login Falhou 🔒')

# #exemplo 4 

# import pwinput
# cadastro = ('admin','admin123')
# print(10*'=','🔒Tela de Login🔒',10*'=')
# usuario = input('Digite o usúario:')
# senha = pwinput.pwinput(prompt='Digite a senha: ',mask='*')

# if usuario == cadastro[0] and senha == cadastro[1]:      
#     print('Login Autorizado 🔒')
# else:
#     print('Login Falhou 🔒')