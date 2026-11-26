# Lista com filmes ja cadastrados
filmes = [
    {
        "codigo": 1,
        "titulo": "Titanic",
        "genero": "Romance",
        "ano": 1997,
        "nota": 9.0
    },
    {
        "codigo": 2,
        "titulo": "Avatar",
        "genero": "Ficcao Cientifica",
        "ano": 2009,
        "nota": 8.5
    },
    {
        "codigo": 3,
        "titulo": "Harry Potter",
        "genero": "Fantasia",
        "ano": 2001,
        "nota": 9.5
    }
]


# Funcao para mostrar o menu
def exibir_menu():
    print("\n===== CATALOGO DE FILMES =====")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes")
    print("3 - Buscar filme")
    print("4 - Remover filme")
    print("5 - Sair")


# Funcao para cadastrar um filme
def cadastrar():
    try:
        codigo = int(input("Digite o codigo do filme: "))

        for filme in filmes:
            if filme["codigo"] == codigo:
                print("Esse codigo ja esta cadastrado!")
                return

        titulo = input("Digite o titulo: ")
        genero = input("Digite o genero: ")
        ano = int(input("Digite o ano: "))
        nota = float(input("Digite a nota: "))

        novo_filme = {
            "codigo": codigo,
            "titulo": titulo,
            "genero": genero,
            "ano": ano,
            "nota": nota
        }

        filmes.append(novo_filme)
        print("Filme cadastrado com sucesso!")

    except ValueError:
        print("Erro! Digite valores numericos validos.")


# Funcao para listar os filmes
def listar():
    if len(filmes) == 0:
        print("Nenhum filme cadastrado.")
        return

    print("\n===== FILMES CADASTRADOS =====")

    for filme in filmes:
        print("-------------------------")
        print("Codigo:", filme["codigo"])
        print("Titulo:", filme["titulo"])
        print("Genero:", filme["genero"])
        print("Ano:", filme["ano"])
        print("Nota:", filme["nota"])


# Funcao para buscar um filme
def buscar():
    nome = input("Digite o titulo do filme que deseja buscar: ")

    encontrado = False

    for filme in filmes:
        if filme["titulo"].lower() == nome.lower():
            print("\nFilme encontrado!")
            print("Codigo:", filme["codigo"])
            print("Titulo:", filme["titulo"])
            print("Genero:", filme["genero"])
            print("Ano:", filme["ano"])
            print("Nota:", filme["nota"])

            encontrado = True
            break

    if encontrado == False:
        print("Filme nao encontrado.")


# Funcao para remover um filme
def remover():
    try:
        codigo = int(input("Digite o codigo do filme que deseja remover: "))

        for i in range(len(filmes)):
            if filmes[i]["codigo"] == codigo:
                filmes.pop(i)
                print("Filme removido com sucesso!")
                return

        print("Filme nao encontrado.")

    except ValueError:
        print("Digite um codigo numerico valido.")


# Programa principal
while True:
    exibir_menu()

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        buscar()

    elif opcao == "4":
        remover()

    elif opcao == "5":
        print("Sistema encerrado. Obrigado!")
        break

    else:
        print("Opcao invalida! Tente novamente.")
