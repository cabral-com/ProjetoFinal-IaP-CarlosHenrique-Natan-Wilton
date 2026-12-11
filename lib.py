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

    tempo = int(input("Entendido! agora digite o tempo do intervalo: "))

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


def mostrar_opcoes(duracao):
    print("\n=== MENU DO STATIC TEMPORIZADOR ===")
    print("1 - Consultar informações")
    print("2 - Sair")
    print("3 - Mostrar duração do último intervalo")

    opcao = int(input("Escolha uma opção: 1/2/3 "))
    print("\n" * 50)

    if opcao == 1:
        print("Acessando seu histórico de uso...")
    elif opcao == 2:
        print("Saindo do sistema...")
    elif opcao == 3:
        print("Consultando a duração do último intervalo...")
        print("Duração do último intervalo (segundos):", duracao)
    else:
        print("Opção inválida!")
    return opcao



def direcionar_temporizador():
    print("\n Iniciando serviço de temporização...")
    print("\n" * 50)



def modificar_historico():
    escolha = input("TICTAC... Static Temporizador na área! No histórico, você deseja: VISUALIZAR / ALTERAR / EXCLUIR? ")
    return escolha.strip().lower()


def alteracao_historico():
    with open("historico.txt", "r") as arq:
        historico = arq.readlines()

    print("Histórico atual:")
    for i, registro in enumerate(historico):
        print(f"{i + 1}: {registro.strip()}")

    indice = int(input("Digite o número do registro que deseja alterar: ")) - 1

    if 0 <= indice < len(historico):
        novo_registro = input("Digite o novo registro: ")
        historico[indice] = novo_registro + "\n"

        with open("historico.txt", "w") as arq:
            arq.writelines(historico)

        print("Registro alterado com sucesso.")
    else:
        print("Índice inválido.")


def exclusao_historico():
    with open("historico.txt", "r") as arq:
        historico = arq.readlines()

    print("Histórico atual:")
    for i, registro in enumerate(historico):
        print(f"{i + 1}: {registro.strip()}")

    indice = int(input("Digite o número do registro que deseja excluir: ")) - 1

    if 0 <= indice < len(historico):
        historico.pop(indice)

        with open("historico.txt", "w") as arq:
            arq.writelines(historico)

        print("Registro excluído com sucesso.")
    else:
        print("Índice inválido.")

def consultar_historico(): # Função de consulta de dados no histórico
        with open("historico.txt", "r") as arq:
            historico = arq.read()
        print("Histórico de uso:")
        print(historico)

def inclusao_historico(registro, duracao): # Função de inclusão de dados no histórico
        with open("historico.txt", "a") as arq:
            arq.write(registro + " - Duração: " + duracao +"\n")
            print("Registro adicionado ao histórico.")