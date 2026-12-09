# Módulo da equipe -> Os blocos necessitam ser feitos em ordem cronológica!

# Bloco 1 (Carlos Henrique, escolheu o bloco) - 3 funções de interação via terminal: recepção, aviso com opções (fazer uma matriz de opções 2x2 e imprimir usando laços) e mensagem resposta.

def receber_dados():
    print("=== SISTEMA DE INTERVALOS ===")

    nome = input("Digite seu nome: ")
    tempo = int(input("Digite o tempo do intervalo: "))

    print("\nDados recebidos!")
    print("Nome:", nome)
    print("Tempo:", tempo, "segundos")

    return nome, tempo


def mostrar_opcoes():
    print("\n=== MENU ===")
    print("1 - Iniciar intervalo")
    print("2 - Consultar informações")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("Intervalo selecionado!")
    elif opcao == "2":
        print("Consulta selecionada!")
    elif opcao == "3":
        print("Saindo do sistema...")
    else:
        print("Opção inválida!")


def criar_matriz():
    matriz = []

    print("\nDigite os valores da matriz 2x2:")

    for i in range(2):
        linha = []

        for j in range(2):
            valor = int(input(f"Digite o valor [{i}][{j}]: "))
            linha.append(valor)

        matriz.append(linha)

    print("\nMatriz digitada:")

    for linha in matriz:
        for valor in linha:
            print(valor, end=" ")
        print()

    return matriz

# Bloco 2 (Natan, bloco 2 restou e foi designado para o componente)- 3 funções de comparação: direcionar serviços de temporização, verificar erros de digitação em entradas (input) e acionar interação com histórico.



def direcionar_temporizador(servico):
    print("\nIniciando serviço de temporização...")
    servico()


def verificar_entrada(mensagem):
    while True:
        try:
            valor = int(input(mensagem))

            if valor < 0:
                print("Digite um número positivo!")
            else:
                return valor

        except ValueError:
            print("Entrada inválida! Digite apenas números.")


def acionar_historico(consulta):
    print("\nAcessando o histórico...")
    consulta()


# Bloco 3 (Wilton C. , escolheu e irá fazer com ajuda da monitoria)- 4 funções de modelagem CRUD do histórico: incluir uso em arquivo via instrução open, chamar arquivo para consulta de usos, [ALTERAR E EXCLUIR AINDA PESQUISAR]