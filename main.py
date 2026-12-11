import lib
import servicos
import time


# Import de servicos.py & lib.py
# Menu / interface

nome, servico_temporizador, tempo = lib.receber_dados()

lib.direcionar_temporizador()

inicio_intervalo = time.perf_counter()

servicos.intervalo_temporizador(servico_temporizador, tempo)

fim_intervalo = time.perf_counter()
duracao = servicos.registros_intervalo(inicio_intervalo, fim_intervalo)
print("Duração do intervalo (segundos):", duracao)

registro = servicos.registros_data()
opcao = lib.mostrar_opcoes()
lib.inclusao_historico(opcao, registro)

if opcao == 1:
    escolha = lib.modificar_historico()
    if escolha == "visualizar":
        lib.consultar_historico()
    elif escolha == "alterar":
        lib.alteracao_historico()
    elif escolha == "excluir":
        lib.exclusao_historico()
    else:
        print("Opção de histórico inválida.")

elif opcao == 2:
    print("Encerrando programa.")


