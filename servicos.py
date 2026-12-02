import time 
# 4 Funções de suporte ao temporizador

# 1. Intervalo com exibição na tela (time.sleep) - CARLOS HENRIQUE; 2. Registrar em string o intervalo e detalhes da data (time.strftime) - WILTON CABRAL; 3. Alterar o intervalo pela escolha do usuário (time.sleep com um input) - PENDENTE!; 4. Pausa e retomada (time.perf_counter com operações de diferença e depois retoma) - PENDENTE!

def registros_data (): #Transforma data atual em string
    registro_agora = time.localtime()
    registro = time.strftime("%a, %d %b %Y %H:%M:%S, fuso: %z em relação a Greenwich.", registro_agora)
    return registro

#Tentar converter para pt-BR!

print(registros_data()) #Teste