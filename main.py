import lib
import servicos
import time


# Import de servicos.py & lib.py subsequentemente
# Menu / interface
# Lembrar das funções que utilizam inicio_intervalo e fim_intervalo

nome, servico_temporizador, tempo = lib.receber_dados()

lib.direcionar_temporizador()

inicio_intervalo = time.perf_counter()

servicos.intervalo_temporizador(servico_temporizador, tempo)

time.sleep(600)

opcao = lib.mostrar_opcoes()

if opcao == 1:
    lib.modificar_historico()
    escolha = lib.modificar_historico()
    if escolha == "visualizar":
        lib.acionar_historico(lib.consultar_historico)
    elif escolha == "alterar":
        lib.acionar_historico(lib.alteracao_historico)
    elif escolha == "excluir":
        lib.acionar_historico(lib.exclusao_historico)

if opcao == 2:
    servicos.intervalo_temporizador is None
    fim_intervalo = time.perf_counter()

