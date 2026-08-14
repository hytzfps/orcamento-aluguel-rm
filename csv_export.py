import csv


def gerar_csv(orcamento, parcelas_contrato, nome_arquivo="orcamento_rm.csv"):

    valor_contrato_parcela = orcamento.valor_parcela_contrato(
        parcelas_contrato
    )

    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as arquivo:

        escritor = csv.writer(
            arquivo,
            delimiter=";",
            lineterminator="\n"
        )

        escritor.writerow([
            "Parcela",
            "Aluguel",
            "Contrato",
            "Total Mensal"
        ])

        for parcela in range(1, 13):

            if parcela <= parcelas_contrato:
                contrato = valor_contrato_parcela
            else:
                contrato = 0

            total = orcamento.valor_aluguel + contrato

            escritor.writerow([
                parcela,
                f"{orcamento.valor_aluguel:.2f}".replace(".", ","),
                f"{contrato:.2f}".replace(".", ","),
                f"{total:.2f}".replace(".", ",")
            ])

    return nome_arquivo