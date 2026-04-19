from models.produto import Produto
from models.responsavel import Responsavel
from sistema.sistema_estoque import SistemaEstoque



def menu():
    print("\n===== CONTROLE DE ESTOQUE =====")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Consultar estoque")
    print("0 - Sair")


def ler_inteiro(msg):

    while True:

        try:
            valor = int(
                input(msg)
            )

            if valor <= 0:
                print(
                    "Digite um número maior que zero."
                )
                continue

            return valor

        except ValueError:

            print(
                "Digite um número válido."
            )


def listar_produtos(sistema):

    print("\n--- PRODUTOS ---")

    if not sistema.produtos:
        print("Nenhum produto cadastrado.")
        return

    for p in sistema.listar_produtos():
        print(p)



def obter_produto(sistema):

    listar_produtos(sistema)

    id_produto = ler_inteiro("\nDigite ID do produto: ")

    produto = sistema.buscar_produto(id_produto)

    if produto:
        return produto


    print("Produto não existe.")

    opc = input(
        "Cadastrar novo produto? (s/n): "
    )

    if opc.lower() == "s":

        nome = input("Nome do produto: ")

        novo = Produto(
            id_produto,
            nome,
            0
        )

        sistema.adicionar_produto(novo)

        print("Produto cadastrado.")

        return novo


    return None



def obter_responsavel(sistema):

    print("\nResponsáveis:")

    for r in sistema.responsaveis.values():
        print(r)


    while True:

        try:
            id_resp = int(
                input("ID do responsável: ")
            )

            break

        except ValueError:
            print(
                "Erro: digite apenas números para o ID."
            )


    resp = sistema.buscar_responsavel(id_resp)


    if resp:
        return resp


    print("Responsável não existe.")

    nome = input(
        "Nome do responsável: "
    )

    novo = Responsavel(
        id_resp,
        nome
    )

    sistema.adicionar_responsavel(novo)

    return novo



def adicionar_item(sistema):

    produto = obter_produto(sistema)

    if not produto:
        return

    qtd = ler_inteiro("Quantidade para adicionar: ")

    resp = obter_responsavel(sistema)

    sucesso, msg = sistema.registrar_movimentacao(
        "entrada",
        produto.id_produto,
        qtd,
        resp.id_responsavel
    )

    print(msg)



def remover_item(sistema):

    listar_produtos(sistema)


    while True:

        id_produto = ler_inteiro(
            "ID produto: "
        )

        produto = sistema.buscar_produto(
            id_produto
        )

        if produto:
            break

        print(
            "Produto não encontrado. Tente novamente."
        )


    qtd = ler_inteiro(
        "Quantidade para remover: "
    )

    resp = obter_responsavel(
        sistema
    )

    sucesso, msg = sistema.registrar_movimentacao(
        "saida",
        id_produto,
        qtd,
        resp.id_responsavel
    )

    print(msg)



def consultar(sistema):

    print("\n===== ESTOQUE =====")

    for p in sistema.listar_produtos():
        print(p)


    print("\n--- Últimas movimentações ---")

    for mov in sistema.movimentacoes[-5:]:
        print(mov)



def main():

    sistema = SistemaEstoque()
    sistema.carregar_produtos()


    while True:

        menu()

        op = input("\nEscolha: ")


        if op == "1":
            adicionar_item(sistema)

        elif op == "2":
            remover_item(sistema)

        elif op == "3":
            consultar(sistema)

        elif op == "0":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")



if __name__ == "__main__":
    main()