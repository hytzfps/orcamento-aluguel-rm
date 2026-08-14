class Imovel:
    def __init__(self, tipo, valor_base):
        self.tipo = tipo
        self.valor_base = valor_base


class Apartamento(Imovel):
    def __init__(self):
        super().__init__("Apartamento", 700.00)


class Casa(Imovel):
    def __init__(self):
        super().__init__("Casa", 900.00)


class Estudio(Imovel):
    def __init__(self):
        super().__init__("Estúdio", 1200.00)