from unittest import case
import Erros
import time

def adicionar_itens(carrinho):
    # Poderia ter feito com dicionarios, seria bem melhor, mas optei por listas por querer praticar lógica :D
    item = input("Digite o nome do item que deseja adicionar.\n").strip().capitalize()
    item_existe = False
    for j in carrinho:
        if item in j:
            item_existe = True
            confirmar_compra = input(
                "Esse item já está na sua lista, deseja adicionar mais unidades?\nS/N\n").strip().lower()
            if confirmar_compra[0] == 's':
                quantidade = Erros.verificar_int(f"Quantas unidades de {item} você deseja adicionar?\n")
                j[1] += quantidade
                print("Item adicionado com sucesso!")
                input("Pressione ENTER para continuar...")
            else:
                print("Tudo certo! Cancelamos a adição!")
                input("Pressione ENTER para continuar...")

    if item_existe == False:
        compras = []
        compras.append(item)
        quantidade = Erros.verificar_int(f"Quantas unidades de {item} você deseja adicionar?\n")
        compras.append(quantidade)
        carrinho.append(compras)
        print("Item adicionado com sucesso!")


def remover_itens(carrinho):
    print("-" * 30)
    for indice, j in enumerate(carrinho, start=1):
        print(f"{indice}. Item: {j[0]} - Quantidade: {j[1]}\n")
    print("-" * 30)
    item = Erros.verificar_int(f"Qual item deseja remover?\n")


    for indice, j in enumerate (carrinho, start=1):
        if item == indice:
            quantidade_suposta = Erros.verificar_int(f"Quantas unidades deseja remover?\n")
            if quantidade_suposta >= j[1]:
                carrinho.remove(j)
            else:
                j[1] -= quantidade_suposta
            break
    print("Item removido com sucesso!")
    input("Pressione ENTER para continuar...")


def mostrar_itens(carrinho):
    print("-" * 30)
    for indice, j in enumerate(carrinho, start=1):
        print(f"{indice}. Item: {j[0]} - Quantidade: {j[1]}\n")
    print("-" * 30)
    input("Pressione ENTER para continuar...")


def limpar_itens(carrinho):
    confirmar = str(input("Deseja realmente limpar a lista? Digite S para sim, ou qualquer outro caracter para cancelar a ação.\n").strip().lower())
    if confirmar[0] == 's':
        carrinho.clear()
    else:
        print("Tudo certo! Pode continuar suas compras!!")


def menu(carrinho):
    while True:
        print("-" * 13 + "MENU" + "-" * 13)
        print(f"1 - Adicionar item\n2 - Remover item\n3 - Mostrar lista\n4 - Limpar lista\n5 - Sair")
        print("-" * 30)
        opcao = Erros.verificar_int(f"")
        match opcao:
            case 1:
                adicionar_itens(carrinho)
            case 2:
                remover_itens(carrinho)
            case 3:
                mostrar_itens(carrinho)
            case 4:
                limpar_itens(carrinho)
            case 5:
                print("Obrigado por utilizar o sistema!")
                time.sleep(5)
                exit()
            case _:
                print("Opção inválida!")
                input("Pressione ENTER para continuar...")
