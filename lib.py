import servicos
import time
# Módulo da equipe
def receber_dados():
    print("=== SISTEMA DE INTERVALOS DO STATIC TEMPORIZADOR ===")

    nome = input("Olá! Eu sou o Static Temporizador. Qual seu nome? ")
    servico_temporizador = input(f"Prazer em te conhecer, {nome}! Qual serviço de temporização você deseja utilizar? (Ex: Contagem de horas, Contagem de minutos ou Contagem de segundos) ")

    if servico_temporizador.strip().lower() not in ["contagem de horas", "contagem de minutos", "contagem de segundos"]:
        print("Serviço inválido! Digite exatamente: Contagem de horas, Contagem de minutos ou Contagem de segundos.")
        servico_temporizador = input("Tente novamente: ")

    tempo = verificar_entrada("Entendido! agora digite o tempo do intervalo: ")

    if tempo <= 0:
        print("Tempo inválido! Usando 1 por padrão.")
        tempo = 1

    print("\n Dados recebidos!")
    print("Nome:", nome)
    print("Serviço de temporização:", servico_temporizador)
    print("Tempo:", tempo)
    time.sleep(2)
    print("\n" * 50)

    return nome, servico_temporizador, tempo


def mostrar_opcoes():
    print("\n=== MENU DO STATIC TEMPORIZADOR ===")
    print("1 - Consultar informações")
    print("2 - Sair")
    print("3 - Mostrar duração do último intervalo")

    opcao = int(input("Escolha uma opção: 1/2/3"))
    print("\n" * 50)

    if opcao == 1:
        print("Acessando seu histórico de uso...")
    elif opcao == 2:
        print("Saindo do sistema...")
    elif opcao == 3:
        print("Consultando a duração do último intervalo...")
    else:
        print("Opção inválida!")
    return opcao



def direcionar_temporizador():
    print("\n Iniciando serviço de temporização...")
    print("\n" * 50)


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


def modificar_historico():
    escolha = input("TICTAC... Static Temporizador na área! No histórico, você deseja: VISUALIZAR / ALTERAR / EXCLUIR? ")
    return escolha.strip().lower()


def alteracao_historico():
    try:
        with open("historico.txt", "r") as arq:
            historico = arq.readlines()
    except FileNotFoundError:
        print("Histórico ainda não existe.")
        return

    print("Histórico atual:")
    for i, registro in enumerate(historico):
        print(f"{i + 1}: {registro.strip()}")

    indice = verificar_entrada("Digite o número do registro que deseja alterar: ") - 1

    if 0 <= indice < len(historico):
        novo_registro = input("Digite o novo registro: ")
        historico[indice] = novo_registro + "\n"

        with open("historico.txt", "w") as arq:
            arq.writelines(historico)

        print("Registro alterado com sucesso.")
    else:
        print("Índice inválido.")


def exclusao_historico():
    try:
        with open("historico.txt", "r") as arq:
            historico = arq.readlines()
    except FileNotFoundError:
        print("Histórico ainda não existe.")
        return

    print("Histórico atual:")
    for i, registro in enumerate(historico):
        print(f"{i + 1}: {registro.strip()}")

    indice = verificar_entrada("Digite o número do registro que deseja excluir: ") - 1

    if 0 <= indice < len(historico):
        historico.pop(indice)

        with open("historico.txt", "w") as arq:
            arq.writelines(historico)

        print("Registro excluído com sucesso.")
    else:
        print("Índice inválido.")

def consultar_historico(opcao): # Função de consulta de dados no histórico
    if opcao == "1":
        with open("historico.txt", "r") as arq:
            historico = arq.read()
        print("Histórico de uso:")
        print(historico)

def inclusao_historico(opcao, registro): # Função de inclusão de dados no histórico
    if opcao == "2":
        with open("historico.txt", "a") as arq:
            arq.write(registro + "\n")
            print("Registro adicionado ao histórico.")