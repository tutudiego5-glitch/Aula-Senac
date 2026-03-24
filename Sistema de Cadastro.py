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
    opcao = input('Escolha uma opção:')
    if opcao == '1':
        print('\n--- Cadastro do cliente ---')
        nome_cliente = input('Digite o nome do cliente:')
        telefone_cliente = input('Digite o telefone:')
        pet = input('Digite o nome do pet:')
        email_cliente = input('Digite o email do cliente:')
        endereco_cliente = input('Digite o endereço do cliente:')
        cliente_cadastrado = True
        print('Cliente cadastrado com sucesso!')
    elif opcao =='2':
        print('\n--- Listar Cliente ---')
        if cliente_cadastrado == True:
            print('Nome:', nome_cliente)
            print('Telefone:', telefone_cliente)
            print('Pet:', pet)
            print('Email:', email_cliente)
            print('Endereço:', endereco_cliente)
            print('Cliente:', cliente_cadastrado)
        else:
            print('! Nenhum cliente cadastrado.')
    elif opcao == '3':
        print('\n--- Editar Cliente ---')
        if cliente_cadastrado == True:
            print('Cliente atual:')
            print('Nome:', nome_cliente)
            print('Telefone:', telefone_cliente)
            print('Pet:', pet)
            print('Email:', email_cliente)
            print('Endereço:', endereco_cliente)
            # Permite manter o valor ap pressionar enter
            novo_nome = input('Novo nome (Pressione enter para manter):')
            novo_tel = input('Novo telefone (Pressione enter para manter):')
            novo_pet = input('Novo pet (Pressione enter para manter):')
            novo_email = input('Novo email (Pressione enter para manter):')
            novo_endereco = input('Novo endereço (Pressione enter para manter):')
            
            if novo_nome != '':
                novo_cliente = novo_nome
            if novo_tel != '':
                telefone_cliente = novo_tel
            if novo_pet != '':
                pet = novo_pet   
            if novo_email != '':
                email_cliente = novo_email
            if novo_endereco != '':
                endereco_cliente = novo_endereco      

            print(' Cliente atualizado com sucesso')
        else:
            print('! Não há cliente para editar. Cadastre primeiro.')         

    elif opcao == '4':
        print('\n--- Excluir CLiente ---')
        if cliente_cadastrado == True:
            confirmar = input('Tem certeza que deseja excluir? (S/N):').strip().upper()[0]
            if confirmar == 'S':
                #Zera os dados do cliente
                nome_cliente = ''
                telefone_cliente = ''
                pet = ''
                novo_email = ''
                novo_endereco = ''
                cliente_cadastrado = False
                print('Cliente excluído com sucesso !')   
            else:
                print('Operação cancelada. Cliente mantido.')
        else:
            print('! Não há cliente para excluir')

    elif opcao == '0':
        print('\nEncerrando o programa...')

    else:
        print('\n! Opção inválida. Tente novamente.')         
