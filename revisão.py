#entrada > processamento > saida
cliente = "joão silva" #atribuição de uma string a uma variavel
cliente = input("digite o nome do cliente: ") #entrada de dados do usuario
print("ola, " + cliente + "! bem-vindo ao nosso sistema.")
print("ola, ", cliente, "! bem-vindo ao nosso sistema.")
print(f"ola, {cliente}! bem-vindo ao nosso sistema.")
print("ola, {}! bem-vindo ao nosso sistema.".format(cliente)) #saida de dados para usuario
cliente_telefone = "(91)99999-0000"
cliente = input("digite o telefone do cliente: ")
print("ola, " + cliente_telefone + "! bem vindo ao sistema.")
print(f"ola, {cliente_telefone}! bem-vindo ao nosso sistema")
print(f"o cliente  {cliente} e o telefone {cliente_telefone}")





print("\n===== menu cliente ====")
print("1 - cadastrar cliente")
print("2 - listar cliente")
print("3 - sair")


opcao = ""
while opcao != "3":
    print("\n===== menu cliente ====")
    print("1 - cadastrar cliente")
    print("2 - listar cliente")
    print("3 - sair")
    opcao = input("escolha uma opção: ") #entrada de dados do usuario
    if opcao == "1":
        print("opção 1 selecionada: cadastrar cliente")
    elif opcao == "2":
        print("opção 2 selcionada: listar cliente")
    elif opcao =="3":
        print("opção 3 selcionada: sair")
    else:
        print("opção invalida. por favor, selecione uma opção valida.")
