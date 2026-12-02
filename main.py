from datetime import date
servicos = [] 
while True:

    print("==============================")
    print("       SISTEMA LAVA-JATO")
    print("==============================")

    print("1 - Cadastrar cliente")
    print("2 - Cadastrar veículo")
    print("3 - Registrar lavagem")
    print("4 - Consultar serviços")
    print("5 - Consultar faturamento")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")
    print (opcao)
    if opcao == "1":

        nome = input("Digite o nome do cliente: ")
        telefone = input("Digite o telefone: ")

        print("Cliente cadastrado com sucesso!")
        print("Nome:", nome)
        print("Telefone:", telefone)

    elif opcao == "2":

        nome_proprietario = input("Nome do proprietário: ")
        modelo = input("Modelo do veículo: ")
        placa = input("Placa do veículo: ")

        print("Veículo cadastrado com sucesso!")
        print("Proprietário:", nome_proprietario)
        print("Modelo:", modelo)
        print("Placa:", placa)

    elif opcao == "3":

        nome_cliente = input("Nome do cliente: ")
        modelo_carro = input("Modelo do carro: ")

        print("TIPO DE LAVAGEM")
        print("1 - Lavagem simples - R$ 50,00")
        print("2 - Lavagem completa - R$ 70,00")

        tipo = input("Escolha a lavagem: ")

        if tipo == "1":
            valor = 50
            servico = "Lavagem simples"

        elif tipo == "2":
            valor = 70
            servico = "Lavagem completa"

        else:
            print("Tipo de lavagem inválido!")
            continue

        print("==============================")
        print("LAVAGEM REGISTRADA!")
        servicos.append([nome_cliente, modelo_carro, servico, valor, date.today()])
        print("Cliente:", nome_cliente)
        print("Veículo:", modelo_carro)
        print("Serviço:", servico)
        print("Valor: R$", valor)
        print("Data: ", date.today())

    elif opcao == "4":
        print()

        for item in servicos:
         print("consulta de serviços")


    elif opcao == "5":

        print("Consulta de faturamento")
        total = sum(item[3] for item in servicos)
        print("Faturamento total: R$ {:.2f}".format(total))
        print("Total de faturamento: R$ {:.2f}".format(total))
    elif opcao == "0":

        print("Sistema encerrado!")
        break

    else:

        print("Opção inválida!")
        