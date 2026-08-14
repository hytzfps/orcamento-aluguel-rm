# Orçamento de Aluguel - R.M. Imobiliária

## Sobre o projeto

O projeto consiste em uma aplicação desenvolvida em Python para auxiliar a imobiliária R.M. na realização de orçamentos de aluguel.

O sistema permite escolher o tipo de imóvel e informar as características desejadas. A partir dessas informações, o programa calcula o valor mensal do aluguel, os adicionais, possíveis descontos e o valor do contrato imobiliário.

Também é possível gerar um arquivo CSV contendo as 12 parcelas do orçamento.

## Tipos de imóveis

O sistema trabalha com três tipos de imóveis:

### Apartamento

* Valor inicial: R$ 700,00;
* Segundo quarto: acréscimo de R$ 200,00;
* Vaga de garagem: acréscimo de R$ 300,00;
* Desconto de 5% para pessoas que não possuem crianças.

### Casa

* Valor inicial: R$ 900,00;
* Segundo quarto: acréscimo de R$ 250,00;
* Vaga de garagem: acréscimo de R$ 300,00.

### Estúdio

* Valor inicial: R$ 1.200,00;
* Duas vagas de estacionamento: R$ 250,00;
* Cada vaga adicional: R$ 60,00.

## Contrato

O valor do contrato imobiliário é de R$ 2.000,00.

O cliente pode escolher o pagamento do contrato em até 5 parcelas.

## Funcionalidades

O sistema permite:

* Escolher o tipo de imóvel;
* Informar a quantidade de quartos;
* Adicionar vaga de garagem;
* Informar a quantidade de vagas de estacionamento para estúdios;
* Informar se o cliente possui crianças;
* Aplicar o desconto de 5% nos apartamentos quando necessário;
* Calcular o valor final do aluguel;
* Calcular o parcelamento do contrato;
* Gerar as 12 parcelas do orçamento;
* Criar um arquivo CSV para consulta no Excel.

## Estrutura do projeto

```text
orcamento_aluguel_rm/
│
├── main.py
├── imovel.py
├── orcamento.py
├── csv_export.py
└── README.md
```

### main.py

Arquivo principal do programa. É responsável por apresentar as opções e receber as informações fornecidas pelo usuário.

### imovel.py

Contém as classes dos imóveis utilizados no sistema: apartamento, casa e estúdio.

### orcamento.py

Responsável pelos cálculos do aluguel, adicionais, desconto e parcelamento do contrato.

### csv_export.py

Responsável pela criação do arquivo CSV com as 12 parcelas do orçamento.

## Tecnologias utilizadas

* Python 3
* Visual Studio Code
* Programação Orientada a Objetos
* Biblioteca CSV

## Como executar

Com o Python instalado, abra a pasta do projeto no Visual Studio Code.

No terminal, execute:

```text
python main.py
```

Depois, siga as opções apresentadas pelo programa.

## Arquivo CSV

Após finalizar o orçamento, o programa pergunta se o usuário deseja gerar o arquivo CSV.

Quando confirmado, será criado o arquivo:

```text
orcamento_rm.csv
```

O arquivo contém as seguintes informações:

* Número da parcela;
* Valor do aluguel;
* Valor do contrato;
* Total mensal.

O arquivo pode ser aberto no Excel para visualizar as 12 parcelas.

## Exemplo

Um exemplo de orçamento utilizando um apartamento com 2 quartos, uma vaga de garagem e sem crianças:

```text
Apartamento:       R$ 700,00
Segundo quarto:    R$ 200,00
Garagem:           R$ 300,00
Subtotal:          R$ 1.200,00
Desconto de 5%:    R$ 60,00

Aluguel mensal:    R$ 1.140,00

Contrato:          R$ 2.000,00
Parcelamento:      5x de R$ 400,00
```

## Objetivo

O objetivo do projeto é colocar em prática os conhecimentos de programação em Python, utilizando estruturas condicionais, funções, classes, objetos, cálculos e geração de arquivos.
