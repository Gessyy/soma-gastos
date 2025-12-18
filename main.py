gastos = []

while True:
    print("""
----------- CÁLCULO DE GASTOS --------------
1 - Adicionar gastos
2 - Listar gastos
3 - Total de gastos
0 - Sair
""")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        descricao = input("Descrição do gasto: ")
        valor = float(input("Valor do gasto: R$ "))
        gastos.append(valor)
        print("Gasto adicionado com sucesso!")

    elif opcao == "2":
        if len(gastos) == 0:
            print("Nenhum gasto cadastrado.")
        else:
            print("\nLista de gastos:")
            for i, gasto in enumerate(gastos, start=1):
                print(f"{i}º gasto: R$ {gasto:.2f}")

    elif opcao == "3":
        total = sum(gastos)
        print(f"\nTotal de gastos: R$ {total:.2f}")

    elif opcao == "0":
        print("Encerrando o programa.")
        break

    else:
        print("Opção inválida! Tente novamente.")
