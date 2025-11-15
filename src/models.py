class Zona:
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo  # guardo só o tipo textual para diferenciar uso do espaço


class PoliticaEnergetica:
    def __init__(self, nome, descricao, aplicar):
        self.nome = nome
        self.descricao = descricao
        self.aplicar = aplicar


class CenarioEnergetico:
    def __init__(self, nome, descricao, df, resumo):
        self.nome = nome
        self.descricao = descricao
        self.df = df
        self.resumo = resumo
