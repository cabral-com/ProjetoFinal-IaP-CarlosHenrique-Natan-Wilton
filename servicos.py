import time 
# 4 Funções de suporte ao temporizador

# 1. Intervalo com exibição na tela (time.sleep) - CARLOS HENRIQUE; 2. Registrar em string o intervalo e detalhes da data (time.strftime) - WILTON CABRAL


def intervalo(servico_temporizador, tempo):
    segundos = int(input("Digite o tempo em segundos: "))

    minutos = int(input("Digite o tempo em minutos: "))

    horas = int(input("Digite o tempo em horas: "))

    print("Iniciando temporizador...")

    for i in range(segundos, 0, -1):
        print(f"Tempo restante: {i}")
        time.sleep(1)

    # Fazer contagens para minutos e horas
    print("Tempo encerrado!")


def registros_data (): # Transforma data atual em string
    registro_agora = time.localtime()
    registro = time.strftime("%a, %d %b %Y %H:%M:%S, fuso: %z em relação a Greenwich.", registro_agora)
    return registro

def registros_intervalo (inicio_intervalo, fim_intervalo): # Pega o tempo de começo e conclusão dos estudos e retorna invervalo em string
    intervalo = fim_intervalo - inicio_intervalo
    return str(intervalo)

# Tentar converter para pt-BR!

