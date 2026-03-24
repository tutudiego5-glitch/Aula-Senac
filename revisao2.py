# #Entrada > processamento > saída 
# cliente = 'João Silva'  #Atribuição de uma string a uma variável
# cliente = input('Digite o nome do cliente: ') #Entrada de dados do usuário
# print('Olá,' + cliente + '! Bem vindo ao nosso sistema.')
# print('Olá,', cliente, '! Bem vindo ao nosso sistema.')
# print(f'Olá, {cliente} ! Bem vindo ao nosso sistema.')
# print('Olá, {}! Bem vindo ao nosso sistema.'.format(cliente))
# telefoneCliente = input('Digite o número do seu Telefone:')
# print(f'O tefone do {cliente} é: {telefoneCliente}')
# pet = input('Qual nome do seu Pet:')
# print(f'O cliente {cliente}, de telefone {telefoneCliente} tem um Pet chamado {pet}.')
# print('\n=====  MENU CLIENTE =====')
# print('1 - Cadastrar cliente')
# print('2 - Listar cliente')
# print('3 - Sair')
# opcao = input('Escolha uma opção:')
# if opcao == '1':
#         print('Opção selecionada: Cadastrar cliente')
#     elif opcao == '2':
#         print('Opção selecionada: Listar cliente')
#     elif opcao == '3':
#         print('Opção selecionada Sair')
#     else:
#         print(' Opção inválida. Por favor, selecione uma opçao válida')      

# opcao = ''
# while opcao != '3':
#     print('\n=====  MENU CLIENTE =====')
#     print('1 - Cadastrar cliente')
#     print('2 - Listar cliente')
#     print('3 - Sair')  
#     opcao = input('Escolha uma opção:') #entrada de dados do usuário
#     if opcao == '1':
#             print('Opção selecionada: Cadastrar cliente')
#         elif opcao == '2':
#             print('Opção selecionada: Listar cliente')
#         elif opcao == '3':
#             print('Opção selecionada Sair')
#         else:
#             print(' Opção inválida. Por favor, selecione uma opçao válida')      

# idade = 20 #class "int" (inteiro)
# salario = 5800.50 #class "flot" (decimal)
# genero = "m" # class "str" (texto/string)
# nome = 'luis'

# print(type(idade))
# print(type(salario))
# print(type(genero))

# print("O FUNCIONARIO", nome,"tem", idade,"anos e recebe um salario de R$", salario)
# print("O funcionario {} tem {} anos e recebe um salario de R$ {}".format(nome,idade,salario))
# print(f"O funcionario {nome} tem {idade} anos e recebe um salario de R$ {salario:.2f}")

# # entrada como texto
# nome = input("imforme seu nome: ")

# # convenção para inteiro (int)
# idade = int(input("qual sua idade: "))

# # convenção para decimal (float)
# altura = float(input("qual sua altura: "))

# print(f"voce si chama {nome} tem {idade} anos e mede {altura:.2f}")
# ''' calculadora de imc'''
# peso = float(input('qual o seu peso? '))
# altura = float(input('qual sua altura? '))

# imc = peso / altura*2
# print(f'o imc e: {imc:.2f}')

# precoUnit = float(input("preço unitario: "))
# qtdecomprada = int(input("quantidade: "))
# dinheirorec = float(input("valor recebido: "))

# troco = dinheirorec - (qtdecomprada * precoUnit)
# print(f"troco = R$ {troco:.2f}")

# nota = float(input("digite a nota: "))

# if nota <= 4:
#     print("reprovado")
# elif nota <= 6:
#     print("recuperação")
# else:
#     print("aprovado")




# nome = input("qual seu nome? ")
# curso = input("qual seu curso? ")
# ano_inicio = int(input("qual seu ano inicial? "))
# nota_atual = float(input("qual sua nota? "))

# print(f"estudante {nome} do curso {curso} estar no ano {ano_inicio} com nota {nota_atual},")

# i = 0
# while i < 100:
#     print("repitiu",i, "vezes")
#     i += 1 # contador


# for i in range(5):
#     print("ola mundo!")

# for i in range(1, 11):
#     print(i, end=" ")
# print()

# for i in range(0, 21, 2):
#     print(i, end=" ")
# print()    

# for i in range(10, 0, -1):
#     print(i, end=" ")
# print()

# #tabuada sem repetição
# num = int(input("digite um numero para ver a tabuada: "))
# print(f"tabuda do {num}: ")
# for i in range (1, 11):
#     print(f"{num} x {i} = {num * i}")

# #Tabuada usando for
# print('Tabuada de Adição')
# num = int(input('Escolha o número da tabuada:'))
# for c in range(1,11):
#     print(f'{num} + {c} = {num+c}')     
                            
# print('Tabuada de Subtração')
# num = int(input('Escolha o número da tabuada:'))
# for c in range(1,11):
#     print(f'{num} - {c} = {num-c}')    

# print('Tabuada de Multiplicação')
# num = int(input('Escolha o número da tabuada:'))
# for c in range(1,11):
#     print(f'{num} * {c} = {num*c}')  

# print('Tabuada de Divisão')
# num = int(input('Escolha o número da tabuada:'))
# for c in range(1,11):
#     print(f'{num} / {c} = {num/c}') 

# while True: 
#     num = int(input('Escolha o número da tabuada:'))
#     operador = input('Escolha a operação (+, -, *, /):')
#     if operador =='+':
#         for c in range(1,11):
#             print(f'{num} + {c} = {num+c}')
#     elif operador == '-':
#         for c in range(1,11):
#             print(f'{num} - {c} = {num-c}')  
#     elif operador == '*':
#         for c in range(1,11):
#             print(f'{num} * {c} = {num*c}') 
#     elif operador == '/':
#         for c in range(1,11):
#             print(f'{num} / {c} = {num/c}')
#     else:
#         print('Operação inválida. Tente novamente.') ]

# print('Painel de Atendimento Técnico')
# print('Digite o tipo de chamado recebido:')
# print('1 para "Problema de Internet" \n2 para "Problema de Impressora" | \n3 para "Suporte ae Usúario" \n0 para encerrar o turno')
# chamados_internet = chamados_impressora = chamados_suporte = 0
# tipo_chamado = int(input('Digite o tipo de chamado:'))
# while tipo_chamado != 0:
#     if tipo_chamado == 1:
#         chamados_internet += 1
#     elif tipo_chamado == 2:
#         chamados_impressora += 1
#     elif tipo_chamado == 3:
#         chamados_suporte += 1
#     else:
#         print('Tipo de chamado inválido. Tente novamente.')
#     tipo_chamado = int(input('Digite o tipo de chamado:'))
# print('Turno encerrado. Resumo dos atendimentos:')
# print(f'Problema de Internet: {chamados_internet}')
# print(f'Problema de Impressora: {chamados_impressora}')
# print(f'Problema de Suporte: {chamados_suporte}')


# for contador in range(5):
#     nome = input('Digite seu nome:')
#     print(f'Olá, {nome}! Bem vindo ao curso de Programador de Sistema.')
#     print(f'contador contou : {contador+1} vezes')







                        
                                 
                                                        