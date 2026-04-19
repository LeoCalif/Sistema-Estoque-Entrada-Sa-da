class Produto:

    def __init__(self, id_produto, nome, quantidade=0):
        self.id_produto = id_produto
        self.nome = nome
        self.quantidade = quantidade


    def adicionar_estoque(self, qtd):
        self.quantidade += qtd


    def remover_estoque(self, qtd):

        if qtd > self.quantidade:
            return False

        self.quantidade -= qtd
        return True


    def __str__(self):
        return f"ID {self.id_produto} | {self.nome} | Quantidade: {self.quantidade}"