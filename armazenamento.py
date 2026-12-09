import servicos
import lib
# Salvar e carregar dados -> Histórico aqui com uso das instruções "with open(...) as arq:"

opcao = lib.mostrar_opcoes()

if opcao == "1":
    with open("historico.txt", "r") as arq:
        historico = arq.read()
    print("Histórico de uso:")
    print(historico)

if opcao == "2":
    with open("historico.txt", "a") as arq:
        registro = servicos.registros_data()
        arq.write(registro + "\n")

