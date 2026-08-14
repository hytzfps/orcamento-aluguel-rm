from imovel import Apartamento, Casa, Estudio
from orcamento import Orcamento
from csv_export import gerar_csv


def escolher_imovel():

    print("\n===================================")
    print("       R.M IMOBILIÁRIA")
    print("     ORÇAMENTO DE ALUGUEL")
    print("===================================")

    print("\nEscolha o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")

    opcao = input("\nDigite uma opção: ")

    if opcao == "1":
        return Apartamento()

    elif opcao == "2":
        return Casa()

    elif opcao == "3":
        return Estudio()

    else:
        print("\nOpção inválida.")
        return escolher_imovel()


def pergunta_sim_nao(pergunta):

    while True:

        resposta = input(pergunta + " (s/n): ").lower()

        if resposta == "s":
            return True

        elif resposta == "n":
            return False

        else:
            print("Digite apenas S ou N.")


def main():

    imovel = escolher_imovel()

    orcamento = Orcamento(imovel)

    print("\n-----------------------------------")
    print("INFORMAÇÕES DO IMÓVEL")
    print("-----------------------------------")

    print(f"Tipo de imóvel: {imovel.tipo}")
    print(f"Valor inicial: R$ {imovel.valor_base:.2f}")

    if imovel.tipo in ["Apartamento", "Casa"]:

        while True:

            try:
                quartos = int(
                    input("\nQuantidade de quartos (1 ou 2): ")
                )

                if quartos in [1, 2]:
                    break

                print("Digite apenas 1 ou 2.")

            except ValueError:
                print("Digite um número válido.")

        orcamento.adicionar_quarto(quartos)

        garagem = pergunta_sim_nao(
            "Deseja incluir uma vaga de garagem?"
        )

        orcamento.adicionar_garagem(garagem)

        if imovel.tipo == "Apartamento":

            criancas = pergunta_sim_nao(
                "Possui crianças?"
            )

            orcamento.aplicar_desconto_apartamento(
                criancas
            )

    elif imovel.tipo == "Estúdio":

        while True:

            try:

                vagas = int(
                    input(
                        "\nQuantidade de vagas de estacionamento: "
                    )
                )

                if vagas >= 0:
                    break

                print("Digite um número maior ou igual a zero.")

            except ValueError:

                print("Digite um número válido.")

        orcamento.adicionar_vagas_estudio(vagas)

    print("\n===================================")
    print("       ORÇAMENTO FINAL")
    print("===================================")

    print(f"Imóvel: {imovel.tipo}")

    print(
        f"Aluguel mensal: "
        f"R$ {orcamento.valor_aluguel:.2f}"
    )

    print(
        f"Valor do contrato: "
        f"R$ {orcamento.VALOR_CONTRATO:.2f}"
    )

    while True:

        try:

            parcelas = int(
                input(
                    "\nEm quantas vezes deseja "
                    "parcelar o contrato? (1 a 5): "
                )
            )

            if 1 <= parcelas <= 5:
                break

            print("Escolha uma quantidade entre 1 e 5.")

        except ValueError:

            print("Digite um número válido.")

    valor_parcela = orcamento.valor_parcela_contrato(
        parcelas
    )

    print(
        f"\nContrato: {parcelas}x de "
        f"R$ {valor_parcela:.2f}"
    )

    gerar = pergunta_sim_nao(
        "\nDeseja gerar o arquivo CSV "
        "com as 12 parcelas?"
    )

    if gerar:

        arquivo = gerar_csv(
            orcamento,
            parcelas
        )

        print(
            f"\nArquivo gerado com sucesso: "
            f"{arquivo}"
        )

    print("\n===================================")
    print("      ORÇAMENTO FINALIZADO")
    print("===================================")


if __name__ == "__main__":
    main()