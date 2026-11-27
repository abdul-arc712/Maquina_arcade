import robot


def janken():
    maquina = robot.robot()

    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")
    mode = input("Tria el mode (1 o 2): ")

    punts_usuari = 0
    punts_robot = 0
    rondes = 0

    while True:
        if mode == "1" and (punts_usuari == 3 or punts_robot == 3):
            break
        if mode == "2" and rondes == 5:
            break

        usuari = input("Tria (pedra, paper, tisora): ")
        ordinador = maquina.playing()
        print("El robot ha tret:", ordinador)

        if usuari == ordinador:
            print("Empate")
        elif usuari == "pedra" and ordinador == "tisora":
            print("Has guanyat aquesta ronda!!!")
            punts_usuari = punts_usuari + 1
        elif usuari == "paper" and ordinador == "pedra":
            print("Has guanyat aquesta ronda!!!")
            punts_usuari = punts_usuari + 1
        elif usuari == "tisora" and ordinador == "paper":
            print("Has guanyat aquesta ronda!!!")
            punts_usuari = punts_usuari + 1
        else:
            print("El robot ha guanyat aquesta ronda")
            punts_robot = punts_robot + 1

        rondes = rondes + 1
        print("Tu:", punts_usuari)
        print("Robot:", punts_robot)

    if punts_usuari > punts_robot:
        print("Has guanyat la partida!!!")
    elif punts_robot > punts_usuari:
        print("El robot guanya la partida")
    else:
        print("Empat")


def nana():
    nombre = robot.random.randint(1, 100)
    intents = 0

    while True:
        num = int(input("Endevina el número entre (1-100): "))
        intents = intents + 1

        if num < nombre:
            print("Massa baix")
        elif num > nombre:
            print("Massa alt")
        else:
            print("Felicitats!!!  Has encertat en", intents, "intents.")
            break