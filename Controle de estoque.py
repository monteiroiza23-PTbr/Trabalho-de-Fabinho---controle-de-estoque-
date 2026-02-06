
estoque = []

def adicionar_produto():
    nome = input("Nome do produto: ")
    data_entrada = input("Data de entrada: ")
    tipo = input("Tipo do produto (kg/unidade): ")
    data_vencimento = input("Data de vencimento: ")

    if tipo == "kg":
        quantidade_kg = float(input("Quantidade em kg: "))
        quantidade_unidade = 0
    elif tipo == "unidade":
        quantidade_unidade = int(input("Quantidade em unidades: "))
        quantidade_kg = 0
    else:
        print("Tipo inválido!\n")
        return

    produto = {
        "nome": nome,
        "data_entrada": data_entrada,
        "tipo": tipo,
        "quantidade_kg": quantidade_kg,
        "quantidade_unidade": quantidade_unidade,
        "data_vencimento": data_vencimento
    }

    estoque.append(produto)
    print("Produto adicionado com sucesso!\n")


def listar_produtos():
    if len(estoque) == 0:
        print("Estoque vazio.\n")
        return

    for i, produto in enumerate(estoque):
        print(f"\nProduto {i + 1}")
        print("Nome:", produto["nome"])
        print("Data de entrada:", produto["data_entrada"])
        print("Tipo:", produto["tipo"])

        if produto["tipo"] == "kg":
            print("Quantidade em estoque:", produto["quantidade_kg"], "kg")
        else:
            print("Quantidade em estoque:", produto["quantidade_unidade"], "unidades")

        print("Data de vencimento:", produto["data_vencimento"])
    print()



def retirar_produto():
    nome = input("Nome do produto para retirada: ")

    for produto in estoque:
        if produto["nome"] == nome:
            if produto["tipo"] == "kg":
                quantidade = float(input("Quantidade a retirar (kg): "))
                if produto["quantidade_kg"] >= quantidade:
                    produto["quantidade_kg"] -= quantidade
                    print("Retirada realizada com sucesso!\n")
                else:
                    print("Quantidade insuficiente em estoque.\n")
            else:
                quantidade = int(input("Quantidade a retirar (unidades): "))
                if produto["quantidade_unidade"] >= quantidade:
                    produto["quantidade_unidade"] -= quantidade
                    print("Retirada realizada com sucesso!\n")
                else:
                    print("Quantidade insuficiente em estoque.\n")
            return

    print("Produto não encontrado.\n")



def remover_produto():
    nome = input("Nome do produto a remover: ")

    for produto in estoque:
        if produto["nome"] == nome:
            estoque.remove(produto)
            print("Produto removido com sucesso!\n")
            return

    print("Produto não encontrado.\n")



def menu():
    while True:
        print("=== CONTROLE DE ESTOQUE ===")
        print("1 - Adicionar produto")
        print("2 - Listar produtos")
        print("3 - Retirar produto do estoque")
        print("4 - Remover produto")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            retirar_produto()
        elif opcao == "4":
            remover_produto()
        elif opcao == "5":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!\n")


menu()
