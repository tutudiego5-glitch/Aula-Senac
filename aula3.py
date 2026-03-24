# condicional
# estrutura de controle

# estrutura condional simples
# hora = int(input("digite uma hora: "))
# if hora<12:
#     print("bom dia")

#     print("fim do programa" )

    # # estrutura condicinal composta
# hora = int(input("digite uma hora: "))
# if hora<12:
#     print("bom dia")
# else:
#     print("boa tarde")
# print("fim do programa")

# # estrutura condicionalencadeada
# hora = int(input("digite uma hora: "))
# if hora<12:
#     print("bom dia")
# elif hora<18: # elif = else if
#     print("boa tarde")
# else:
#     print("boa noite")

# calculo do imc
# nome = input("qual seu nome?")
# peso = float(input("qual seu peso?"))
# altura = float(input("qual sua altura?"))

# imc = peso / altura**2

# if imc < 16:
#     print(" resultado: baixo peso grau I")
# elif imc <= 16.99:
#     print(" resultado: baixo peso grau II")
# elif imc <= 18.49:
#     print(" resultado: baixo peso grau III")
# elif imc <= 24.99:
#     print(" resultado: peso adeguado")
# elif imc <= 29.99:
#     print(" resultado: sobrepeso")
# elif imc <= 34.99:
#     print(" resultado: obesidade grau I")
# elif imc <= 39.99:
#     print(" resultado: obesidade grau II")
# else:
#     print(" resultado: obesidade grau III")

# # situação escolar
# nota1 = float(input ("digite a 1º nota: "))
# nota2 = float(input("digite a 2º nota: "))
# nota3 = float(input("digite a 3º nota: "))
# nota4 = float(input("digite a 4º nota: "))

# media = (nota1+nota2+nota3+nota4)/4
# print(f"a media final e {media:.2f}")
# if media >=7:
#     print("aprovado")
# elif media >=4:
#     print("recuperação")
# else:
#     print("reprovado")
# #nota de corte para aprovação e 7, recuperação e entre 4 e 6 e abaixo disso e reprovado

#================================
# SISTEMA DE CADASTRO - PETSHOP
#================================
nome_cliente = ''
telefone_cliente = ''
cliente_cadastrado = False


opcao = '' 

while opcao != '0':

    print('\n===== MENU CLIENTE =====')
    print('1 - Cadastrar cliente')
    print('2 - Listar cliente')
    print('3 - Editar cliente')
    print('4 - Excluir cliente')
    print('0 - Sair')

    opcao = input(' Escolha uma opção:')

    if opcao == '1':
        print('\n--- Cadastro do cliente ---')

    elif opcao == '2':
        print('\n--- Listar cliente ---')

    elif opcao == '3':
        print('\n--- Editar cliente ---')

    elif opcao == '4':
        print('\n--- Excluir cliente ---') 

    elif opcao == '0':
        print('\nEncerrando o programa...')

    else:
        print('\n! Opção inválida. Tente novamente.')                    

        