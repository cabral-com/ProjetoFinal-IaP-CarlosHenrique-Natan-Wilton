import servicos
# Módulo da equipe -> Os blocos necessitam ser feitos em ordem cronológica!

# Bloco 1 (Carlos Henrique, escolheu o bloco) - 3 funções de interação via terminal: recepção, aviso com opções (fazer uma matriz de opções 2x2 e imprimir usando laços) e mensagem resposta.

def receber_dados():
    print("=== SISTEMA DE INTERVALOS DO STATIC TEMPORIZADOR ===")

    nome = input("Olá! Eu sou o Static Temporizador. Qual seu nome? ")
    servico_temporizador = input(f"Prazer em te conhecer, {nome}! Qual serviço de temporização você deseja utilizar? (Ex: Contagem de horas, Contagem de minutos ou Contagem de segundos) ")
    tempo = int(input("Entendido! agora digite o tempo do intervalo: "))

    print("\nDados recebidos!")
    print("Nome:", nome)
    print("Serviço de temporização:", servico_temporizador)
    print("Tempo:", tempo, "segundos")

    return nome, servico_temporizador, tempo


def mostrar_opcoes():
    print("\n=== MENU DO STATIC TEMPORIZADOR ===")
    print("1 - Consultar informações")
    print("2 - Sair")
    print("3 - Estatisticas de uso")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("Acessando seu histórico de uso...")
    elif opcao == 2:
        print("Saindo do sistema...")
    elif opcao == 3:
        print("Acessando estatísticas de uso...")
        print("Seu contador continua funcionando, volte para a cronometragem e não perca o ritmo!")
    else:
        print("Opção inválida!")
    return opcao


def criar_matriz(): # verificar necessidade da função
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
    print("\n Iniciando serviço de temporização...")
    #Verificar como chamar mudar de arquivo entre pastas


def verificar_entrada(mensagem): # Mensagem é a opção, se for letra ela é acionada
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


# Bloco 3 - (Wilton Cabral) 3 funções CRUD de inclusão, alteração e exclusão de dados: salvar, carregar e apagar histórico de uso do temporizador.

def modificar_historico():
    escolha = input("TICTAC... Static Temporizador na área! No histórico, você deseja: VISUALIZAR / ALTERAR / EXCLUIR? ")

# Indicar fundamento de inclusão no main