# Dicionário que vai guardar os produtos
# Exemplo:
# estoque = {# "Arroz": 20, "Feijão": 15}

estoque = {}
# while True faz o programa repetir
# até que o usuário escolha sair.

while True:
    # Mostra o menu

    print("\n=== SISTEMA DE ESTOQUE ===")
    print("1 - Adicionar produto")
    print("2 - Ver estoque")
    print("3 - Atualizar quantidade")
    print("4 - Sair")
# Recebe a opção digitada pelo usuário

    opcao = input("Escolha uma opção: ")
 # ======================================
    # OPÇÃO 1 - ADICIONAR PRODUTO
    # ======================================

    if opcao == "1":
        # Pede o nome do produto

        nome = input("Nome do produto: ")
        # Pede a quantidade
        # int() transforma texto em número
        quantidade = int(input("Quantidade: "))
 # Salva no estoque
        estoque[nome] = quantidade
        print("Produto cadastrado!")
  # ======================================
    # OPÇÃO 2 - VER ESTOQUE
    # ======================================

    elif opcao == "2":
        print("\n--- ESTOQUE ---")
        # Percorre todos os itens do estoque
        # produto recebe o nome
        # quantidade recebe a quantidade

        for produto, quantidade in estoque.items():
            print(produto, "-", quantidade)
             # ======================================
    # OPÇÃO 3 - ATUALIZAR QUANTIDADE
    # ======================================
    elif opcao == "3":
        nome = input("Qual produto deseja atualizar? ")
 # Verifica se o produto existe

        if nome in estoque:
            # Atualiza a quantidade

            nova_quantidade = int(input("Nova quantidade: "))
            estoque[nome] = nova_quantidade
            print("Quantidade atualizada!")
        else:
            print("Produto não encontrado.")
 # ======================================
    # OPÇÃO 4 - SAIR
    # ======================================

    elif opcao == "4":
        print("Programa encerrado.")
        break
 # break encerra o while
 
  # ======================================
    # CASO DIGITE UMA OPÇÃO INVÁLIDA
    # ======================================
    else:
        print("Opção inválida.")