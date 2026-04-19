from models.movimentacao import Movimentacao
import json
import os

class SistemaEstoque:

    ARQUIVO = "produtos.json"

    def __init__(self):

        self.produtos = {}
        self.responsaveis = {}
        self.movimentacoes = []


    # -------------------------
    # PRODUTOS
    # -------------------------

    def adicionar_produto(self, produto):
        self.produtos[produto.id_produto] = produto


    def buscar_produto(self, id_produto):
        return self.produtos.get(id_produto)


    def listar_produtos(self):
        return self.produtos.values()


    # -------------------------
    # RESPONSÁVEIS
    # -------------------------

    def adicionar_responsavel(self, responsavel):
        self.responsaveis[responsavel.id_responsavel] = responsavel


    def buscar_responsavel(self, id_responsavel):
        return self.responsaveis.get(id_responsavel)


    # -------------------------
    # MOVIMENTAÇÃO
    # -------------------------

    def registrar_movimentacao(
        self,
        tipo,
        id_produto,
        quantidade,
        id_responsavel
    ):

        if quantidade <= 0:
            return False, "Quantidade inválida"


        produto = self.buscar_produto(id_produto)

        if not produto:
            return False, "Produto não encontrado"


        responsavel = self.buscar_responsavel(id_responsavel)

        if not responsavel:
            return False, "Responsável não encontrado"


        mov = Movimentacao(
            tipo,
            produto,
            quantidade,
            responsavel
        )

        sucesso, msg = mov.executar()

        if sucesso:
            self.movimentacoes.append(mov)
            self.salvar_produtos()
            
        return sucesso, msg
    

    #PERSISTENCIA DE DADOS EM JSON
    def salvar_produtos(self):

        dados = {}

        for id_produto, produto in self.produtos.items():

            dados[id_produto] = {

                "nome": produto.nome,
                "quantidade": produto.quantidade
            }


        with open(
            self.ARQUIVO,
            "w",
            encoding="utf-8"
        ) as arquivo:

            json.dump(
                dados,
                arquivo,
                indent=4,
                ensure_ascii=False
            )

    def carregar_produtos(self):

        if not os.path.exists(
            self.ARQUIVO
        ):
            return


        with open(
            self.ARQUIVO,
            "r",
            encoding="utf-8"
        ) as arquivo:

            dados = json.load(
                arquivo
            )


        for id_produto, dados_prod in dados.items():

            from models.produto import Produto

            produto = Produto(
                int(id_produto),
                dados_prod["nome"],
                dados_prod["quantidade"]
            )

            self.produtos[
                int(id_produto)
            ] = produto