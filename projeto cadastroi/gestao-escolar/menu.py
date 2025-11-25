def menu():
    sistema = sistema()

    while True:
        print("=== SISTEMA DE CADASTRO ===")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Buscar usuário")
        print("4 - editar usuário")
        print("5 - excluir usuário")
        print("6 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            sistema.cadastrar_usuario()
        elif opcao == "2":
            sistema.listar_usuarios()
        elif opcao == "3":
            sistema.buscar_usuario()
        elif opcao == "4":
            sistema.editar_usuario()
        elif opcao == "5":
            sistema.excluir_usuario()
        elif opcao == "6":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!\n")

menu()
