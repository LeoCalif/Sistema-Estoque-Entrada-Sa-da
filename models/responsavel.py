class Responsavel:

    def __init__(self, id_responsavel, nome):
        self.id_responsavel = id_responsavel
        self.nome = nome


    def __str__(self):
        return f"{self.id_responsavel} - {self.nome}"