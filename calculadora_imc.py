# Calculadora de IMC - Nível 3
# Usa: validação de entrada (while + try/except), lista de tuplas,
# lista de dicionários, funções, for e if/elif/else.

# ----------------------------------------------------------------------
# DADOS FIXOS: listas de tuplas (limite_superior, classificação)
# O programa percorre a lista e para na primeira faixa em que imc < limite.
# ----------------------------------------------------------------------
FAIXAS_ADULTO = [
    (18.5, "Abaixo do peso"),
    (25, "Peso normal"),
    (30, "Sobrepeso"),
    (35, "Obesidade grau I"),
    (40, "Obesidade grau II"),
]
ULTIMA_FAIXA_ADULTO = "Obesidade grau III"

FAIXAS_IDOSO = [
    (22, "Abaixo do peso"),
    (27, "Peso adequado"),
]
ULTIMA_FAIXA_IDOSO = "Sobrepeso"

# Classificações que significam "dentro da faixa saudável"
CLASSIFICACOES_SAUDAVEIS = ["Peso normal", "Peso adequado"]

# Lista de dicionários: cada pessoa calculada fica guardada aqui
cadastros = []


# ----------------------------------------------------------------------
# FUNÇÕES DE ENTRADA (com validação)
# ----------------------------------------------------------------------
def ler_texto(mensagem):
    """Repete a pergunta até o usuário digitar algo."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("  Entrada inválida: não deixe em branco.")


def ler_inteiro(mensagem, minimo, maximo):
    """Repete a pergunta até o usuário digitar um número inteiro válido."""
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
            print(f"  Digite um valor entre {minimo} e {maximo}.")
        except ValueError:
            print("  Entrada inválida: digite apenas números inteiros.")


def ler_decimal(mensagem, minimo, maximo):
    """Repete a pergunta até o usuário digitar um número válido (aceita vírgula)."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if minimo <= valor <= maximo:
                return valor
            print(f"  Digite um valor entre {minimo} e {maximo}.")
        except ValueError:
            print("  Entrada inválida: digite apenas números.")


# ----------------------------------------------------------------------
# FUNÇÕES DE CÁLCULO
# ----------------------------------------------------------------------
def classificar(imc, idade):
    """Escolhe a tabela pela idade e devolve a classificação do IMC."""
    if idade >= 60:
        faixas = FAIXAS_IDOSO
        ultima = ULTIMA_FAIXA_IDOSO
    else:
        faixas = FAIXAS_ADULTO
        ultima = ULTIMA_FAIXA_ADULTO

    for limite, nome in faixas:
        if imc < limite:
            return nome
    return ultima


def faixa_de_peso_saudavel(altura, idade):
    """Devolve (peso mínimo, peso máximo) saudáveis para a altura."""
    if idade >= 60:
        imc_min, imc_max = 22, 27
    else:
        imc_min, imc_max = 18.5, 24.9
    return imc_min * altura * altura, imc_max * altura * altura


def mostrar_mensagem(nome, classificacao):
    """Mostra a mensagem de acordo com o resultado."""
    print()
    if classificacao in CLASSIFICACOES_SAUDAVEIS:
        print(f"Parabéns, {nome}! Seu IMC está dentro da faixa considerada saudável para a sua idade.")
        print("Continue com uma alimentação equilibrada, exercícios e check-ups de rotina.")
    elif classificacao == "Abaixo do peso":
        print(f"{nome}, seu IMC está abaixo da faixa considerada saudável.")
        print("Procure um médico ou nutricionista para avaliar sua alimentação e sua saúde.")
    elif classificacao == "Sobrepeso":
        print(f"{nome}, seu IMC está acima da faixa considerada saudável (sobrepeso).")
        print("Cuide da alimentação, pratique exercícios e converse com um profissional de saúde.")
    elif classificacao == "Obesidade grau I":
        print(f"{nome}, seu IMC indica obesidade grau I.")
        print("Procure um profissional de saúde e comece a praticar exercícios com orientação.")
    else:
        # Obesidade grau II ou III
        print(f"{nome}, seu IMC indica: {classificacao}.")
        print("É importante procurar um médico para avaliação e acompanhamento.")


# ----------------------------------------------------------------------
# OPÇÕES DO MENU
# ----------------------------------------------------------------------
def calcular_imc():
    print("\n--- Novo cálculo de IMC ---")
    nome = ler_texto("Nome: ")
    idade = ler_inteiro("Idade (anos): ", 1, 120)

    if idade < 18:
        print("\nO IMC por faixas de adulto não se aplica a menores de 18 anos.")
        print("Para crianças e adolescentes, a avaliação usa curvas de crescimento.")
        print("Procure um pediatra ou médico para orientação.")
        return

    peso = ler_decimal("Peso em kg (ex: 70,5): ", 20, 400)
    altura = ler_decimal("Altura em metros (ex: 1,75): ", 0.5, 2.5)

    imc = peso / (altura * altura)
    classificacao = classificar(imc, idade)
    peso_min, peso_max = faixa_de_peso_saudavel(altura, idade)

    # Dicionário com os dados da pessoa
    pessoa = {
        "nome": nome,
        "idade": idade,
        "peso": peso,
        "altura": altura,
        "imc": round(imc, 2),
        "classificacao": classificacao,
    }
    cadastros.append(pessoa)

    print("\n=== RESULTADO ===")
    print(f"Nome: {nome} | Idade: {idade} anos")
    print(f"IMC: {imc:.2f}")
    print(f"Classificação: {classificacao}")
    print(f"Faixa de peso saudável para {altura:.2f} m: {peso_min:.1f} kg a {peso_max:.1f} kg")
    mostrar_mensagem(nome, classificacao)
    print("\nAviso: o IMC é só uma referência e não substitui a consulta com um profissional de saúde.")
    print("Gestantes e atletas têm critérios próprios de avaliação.")


def listar_cadastros():
    print("\n--- Cadastros realizados ---")
    if len(cadastros) == 0:
        print("Nenhum cadastro ainda.")
        return
    numero = 1
    for pessoa in cadastros:
        print(f"{numero}. {pessoa['nome']}, {pessoa['idade']} anos | "
              f"{pessoa['peso']:.1f} kg | {pessoa['altura']:.2f} m | "
              f"IMC {pessoa['imc']:.2f} | {pessoa['classificacao']}")
        numero += 1


def mostrar_estatisticas():
    print("\n--- Estatísticas ---")
    if len(cadastros) == 0:
        print("Nenhum cadastro ainda.")
        return

    soma = 0
    contagem = {}  # dicionário: classificação -> quantidade
    for pessoa in cadastros:
        soma += pessoa["imc"]
        classificacao = pessoa["classificacao"]
        if classificacao in contagem:
            contagem[classificacao] += 1
        else:
            contagem[classificacao] = 1

    print(f"Total de pessoas: {len(cadastros)}")
    print(f"IMC médio: {soma / len(cadastros):.2f}")
    print("Pessoas por classificação:")
    for classificacao in contagem:
        print(f"  {classificacao}: {contagem[classificacao]}")


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
while True:
    print("\n==============================")
    print("      CALCULADORA DE IMC")
    print("==============================")
    print("1 - Calcular IMC")
    print("2 - Ver cadastros")
    print("3 - Ver estatísticas")
    print("0 - Sair")
    opcao = ler_inteiro("Escolha uma opção: ", 0, 3)

    if opcao == 1:
        calcular_imc()
    elif opcao == 2:
        listar_cadastros()
    elif opcao == 3:
        mostrar_estatisticas()
    else:
        print("Programa encerrado. Cuide da sua saúde!")
        break
