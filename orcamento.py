class Orcamento:
    VALOR_CONTRATO = 2000.00

    def __init__(self, imovel):
        self.imovel = imovel
        self.valor_aluguel = imovel.valor_base

    def adicionar_quarto(self, quantidade):
        if self.imovel.tipo == "Apartamento" and quantidade == 2:
            self.valor_aluguel += 200.00

        elif self.imovel.tipo == "Casa" and quantidade == 2:
            self.valor_aluguel += 250.00

    def adicionar_garagem(self, possui_garagem):
        if possui_garagem and self.imovel.tipo in ["Apartamento", "Casa"]:
            self.valor_aluguel += 300.00

    def adicionar_vagas_estudio(self, quantidade):
        if self.imovel.tipo == "Estúdio" and quantidade >= 2:
            self.valor_aluguel += 250.00

            if quantidade > 2:
                vagas_adicionais = quantidade - 2
                self.valor_aluguel += vagas_adicionais * 60.00

    def aplicar_desconto_apartamento(self, possui_criancas):
        if self.imovel.tipo == "Apartamento" and not possui_criancas:
            self.valor_aluguel *= 0.95

    def valor_parcela_contrato(self, parcelas):
        return self.VALOR_CONTRATO / parcelas