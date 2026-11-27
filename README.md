# Calculadora de IMC em Python

Projeto acadêmico desenvolvido em Python para a disciplina de Lógica de Programação e Estrutura de Dados, do curso de Análise e Desenvolvimento de Sistemas.

## Sobre o projeto

A Calculadora de IMC é uma aplicação desenvolvida em Python que permite calcular o Índice de Massa Corporal (IMC), classificar o resultado de acordo com a faixa etária e acompanhar os cálculos realizados durante a execução do programa.

O projeto foi desenvolvido com o objetivo de aplicar conceitos fundamentais de lógica de programação e estruturas de dados em uma aplicação prática.

## Funcionalidades

- **Cálculo de IMC:** calcula automaticamente o índice utilizando peso e altura informados pelo usuário.
- **Classificação por idade:** utiliza faixas específicas para adultos de 18 a 59 anos e idosos a partir de 60 anos.
- **Validação de dados:** verifica as informações digitadas, impedindo campos vazios e valores inválidos.
- **Aceitação de números decimais:** permite informar peso e altura utilizando vírgula ou ponto.
- **Faixa de peso considerada saudável:** apresenta uma estimativa de intervalo de peso conforme a altura e a faixa etária.
- **Mensagens personalizadas:** apresenta orientações informativas conforme a classificação obtida.
- **Cadastro de cálculos:** armazena temporariamente os resultados realizados durante a execução.
- **Listagem de cadastros:** permite consultar os cálculos registrados.
- **Estatísticas:** apresenta o total de pessoas cadastradas, a média de IMC dos registros e a quantidade de pessoas em cada classificação.

## Menu do programa

O sistema possui quatro opções:

1. Calcular IMC.
2. Consultar cadastros realizados.
3. Visualizar estatísticas e média de IMC.
4. Encerrar o programa.

## Tecnologias e conceitos utilizados

- Python 3.
- Funções (`def`).
- Estruturas condicionais (`if`, `elif` e `else`).
- Estruturas de repetição (`while` e `for`).
- Listas e tuplas.
- Dicionários.
- Tratamento de exceções (`try` e `except`).
- Validação e conversão de dados.
- Operações matemáticas.

## Como executar

1. Instale o Python 3.
2. Faça o download ou clone este repositório.
3. Abra a pasta do projeto no terminal.
4. Execute o arquivo Python:

```bash
python "Calculadora de IMC.py"
```

## Armazenamento dos dados

Os cadastros são armazenados em uma lista de dicionários durante a execução do programa. As estatísticas são calculadas com base nesses registros.

**Importante:** os dados são mantidos apenas temporariamente na memória. Ao encerrar o programa, os cadastros são perdidos.

## Observação

Este projeto possui finalidade acadêmica e educacional. O IMC é apenas um indicador de referência e não substitui uma avaliação individual realizada por um profissional de saúde.

O programa não realiza diagnósticos médicos.

## Autor

**Matheus Ferreira**

Estudante de Análise e Desenvolvimento de Sistemas.
