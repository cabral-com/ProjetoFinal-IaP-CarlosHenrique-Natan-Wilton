import time 
# 4 Funções de suporte ao temporizador


def intervalo_temporizador(servico_temporizador, tempo):
    if servico_temporizador.strip().lower() == "contagem de minutos":
        total_segundos = int(tempo * 60)
    elif servico_temporizador.strip().lower() == "contagem de horas":
        total_segundos = int(tempo * 3600)
    else:
        total_segundos = int(tempo)

    print("Iniciando Static temporizador...")

    for restante in range(total_segundos, 0, -1):
        if servico_temporizador.strip().lower() == "contagem de horas":
            horas = restante // 3600
            minutos = (restante % 3600) // 60
            segundos = restante % 60
            print(f"Tempo restante: {horas}h {minutos}m {segundos}s")

        elif servico_temporizador.strip().lower() == "contagem de minutos":
            minutos = restante // 60
            segundos = restante % 60
            print(f"Tempo restante: {minutos}m {segundos}s")

        else:
            print(f"Tempo restante: {restante}s")

        time.sleep(1)
        print("\n" * 50)

    print("Tempo encerrado!")


def registros_data (): # Transforma data atual em string
    registro_agora = time.localtime()
    registro = time.strftime("%a, %d %b %Y %H:%M:%S, fuso: %z em relação a Greenwich.", registro_agora)
    return registro

def registros_intervalo (inicio_intervalo, fim_intervalo): # Pega o tempo de começo e conclusão dos estudos e retorna invervalo em string
    intervalo = fim_intervalo - inicio_intervalo
    return str(intervalo)


