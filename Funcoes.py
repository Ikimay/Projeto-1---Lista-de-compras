def adicionar_itens(carrinho):
# Poderia ter feito com dicionarios, seria bem melhor, mas optei por listas por querer praticar lógica :D
    item = input("Qual item deseja comprar? ").strip().capitalize()
    item_existe = False
    for j in carrinho:
        if item in j:
            item_existe = True
            confirmar_compra = input("Esse item já está no seu carrinho, deseja comprar mais unidades?\nS/N").strip().lower()
            if confirmar_compra[0] == 's':
                quantidade = int(input(f"Quantas unidades de {item} você deseja comprar? "))
                j[1] += quantidade
            else:
                print("Tudo certo! Cancelamos a adição!")

    if item_existe == False:
        compras = []
        compras.append(item)
        quantidade = int(input(f"Quantas unidades de {item} você deseja comprar? "))
        compras.append(quantidade)
        carrinho.append(compras)

def remover_itens(carrinho):
    item = input("Qual item deseja remover? ").strip().capitalize()
    item_existe = False
    for j in carrinho:
        if item in j:
            item_existe = True
            quantidade_suposta = int(input("Quantas unidades deseja remover? "))
            if quantidade_suposta >= j[1]:
                carrinho.remove(j)
            else:
                j[1] -= quantidade_suposta
            break

    if item_existe == False:
        print("O item não existe no carrinho!")


def mostrar_itens(carrinho):
    print("-"*30)
    for j in carrinho:
        x = 1
        print(f"{x}. Item: {j[0]} - Quantidade: {j[1]}\n")
        x += 1
    print("-"*30)

def limpar_itens(carrinho):
    confirmar = input("Deseja realmente limpar o carrinho? S/N").strip().lower()
    if confirmar[0] == 's':
        carrinho.clear()
    else:
        print("Tudo certo! Pode continuar suas compras!!")

