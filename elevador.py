# Andares permitidos
ANDARES_VALIDOS = [-2, -1, 0, 1, 2, 3, 4]

# Posição inicial dos elevadores
elevador_1 = 0
elevador_2 = 0

# Histórico de chamadas
historico = []



def mostrar_menu():
    print("\n" + "=" * 40)
    print(" SISTEMA DE ELEVADORES ")
    print("=" * 40)
    print("1 - Chamar elevador")
    print("2 - Ver posição dos elevadores")
    print("3 - Ver histórico")
    print("4 - Sair")


def validar_andar(andar):
    return andar in ANDARES_VALIDOS


def solicitar_andares():
    while True:
        try:
            origem = int(input("Informe o andar de origem (-2 a 4): "))
            destino = int(input("Informe o andar de destino (-2 a 4): "))

            if not validar_andar(origem):
                print("❌ Andar de origem inválido!")
                continue

            if not validar_andar(destino):
                print("❌ Andar de destino inválido!")
                continue

            return origem, destino

        except ValueError:
            print("❌ Digite apenas números inteiros!")


def escolher_elevador(origem, pos_a, pos_b):

    distancia_1 = abs(pos_a - origem)
    distancia_2 = abs(pos_b - origem)

    if distancia_1 < distancia_2:
        return "1"
    elif distancia_2 < distancia_1:
        return "2"
    else:
        return "1"


def mover_elevador(nome, posicao, origem, destino):

    print("\n" + "-" * 40)
    print(f"Elevador {nome} selecionado.")
    print(f"Posição atual: {posicao}")

    print(f"\nElevador {nome} indo até o usuário...")

    while posicao != origem:

        if posicao < origem:
            posicao += 1
        else:
            posicao -= 1

        print(f"Elevador {nome} passou pelo andar {posicao}")

    print("\n✅ Usuário embarcou!")

    print(f"\nElevador {nome} indo para o destino...")

    while posicao != destino:

        if posicao < destino:
            posicao += 1
        else:
            posicao -= 1

        print(f"Elevador {nome} passou pelo andar {posicao}")

    print(f"\n✅ Elevador {nome} chegou ao destino!")

    return posicao


def registrar_historico(elevador, origem, destino):

    chamada = {
        "elevador": elevador,
        "origem": origem,
        "destino": destino
    }

    historico.append(chamada)


def mostrar_posicoes():

    print("\n=== POSIÇÃO DOS ELEVADORES ===")
    print(f"Elevador 1: andar {elevador_1}")
    print(f"Elevador 2: andar {elevador_2}")


def mostrar_historico():

    print("\n=== HISTÓRICO DE CHAMADAS ===")

    if len(historico) == 0:
        print("Nenhuma chamada registrada.")
        return

    for indice, chamada in enumerate(historico, start=1):

        print(
            f"{indice}. Elevador {chamada['elevador']} | "
            f"Origem: {chamada['origem']} | "
            f"Destino: {chamada['destino']}"
        )



while True:

    mostrar_menu()

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":

        origem, destino = solicitar_andares()

        elevador_escolhido = escolher_elevador(
            origem,
            elevador_1,
            elevador_2
        )

        if elevador_escolhido == "1":

            elevador_1 = mover_elevador(
                "1",
                elevador_1,
                origem,
                destino
            )

        else:

            elevador_2 = mover_elevador(
                "2",
                elevador_2,
                origem,
                destino
            )

        registrar_historico(
            elevador_escolhido,
            origem,
            destino
        )

    elif opcao == "2":

        mostrar_posicoes()

    elif opcao == "3":

        mostrar_historico()

    elif opcao == "4":

        print("\nEncerrando sistema...")
        print("Obrigado por utilizar o sistema!")
        break

    else:

        print("❌ Opção inválida!")