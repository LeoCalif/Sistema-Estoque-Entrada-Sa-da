from datetime import datetime


class Movimentacao:

    def __init__(self, tipo, produto, quantidade, responsavel):

        self.tipo = tipo
        self.produto = produto
        self.quantidade = quantidade
        self.responsavel = responsavel
        self.data_hora = datetime.now()


    def executar(self):

        if self.tipo == "entrada":

            self.produto.adicionar_estoque(self.quantidade)

            return True, "Entrada realizada com sucesso!"


        elif self.tipo == "saida":

            if not self.produto.remover_estoque(self.quantidade):
                return False, "Erro: estoque insuficiente!"

            return True, "Saída realizada com sucesso!"


        return False, "Tipo inválido"


    def __str__(self):

        return (
            f"[{self.data_hora.strftime('%d/%m/%Y %H:%M:%S')}] "
            f"{self.tipo.upper()} | "
            f"{self.produto.nome} | "
            f"Qtd {self.quantidade} | "
            f"Resp: {self.responsavel.nome}"
        )