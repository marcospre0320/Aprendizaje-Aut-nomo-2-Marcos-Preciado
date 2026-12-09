import random

victorias_jugador = 0
victorias_maquina = 0
empates = 0
ronda = 1
jugar_de_nuevo = "S"

while jugar_de_nuevo == "S" or jugar_de_nuevo == "s":
    print("1. Piedra 2. Papel 3. Tijera 4. Salir")
    entrada = input("Elige una opcion (1-4): ").strip()

    if not entrada.isdigit():
        print("Opcion invalida. Pon un numero del 1 al 4.")
        continue

    eleccion_jugador = int(entrada)

    if eleccion_jugador == 4:
        jugar_de_nuevo = "N"
    elif eleccion_jugador < 1 or eleccion_jugador > 3:
        print("Opcion invalida. Pon 1, 2 o 3 (o 4 para salir).")
    else:
        eleccion_maquina = random.randint(1, 3)
        print(
            f"tu elegiste: {eleccion_jugador} "
            f"maquina eligio: {eleccion_maquina}"
        )
        if eleccion_jugador == eleccion_maquina:
            print("empate en esta ronda")
            empates += 1
        elif (
            (eleccion_jugador == 1 and eleccion_maquina == 3)
            or (eleccion_jugador == 2 and eleccion_maquina == 1)
            or (eleccion_jugador == 3 and eleccion_maquina == 2)
        ):
            print("ganaste esta ronda")
            victorias_jugador += 1
        else:
            print("gana la maquina esta ronda")
            victorias_maquina += 1
        ronda += 1
        print(
            f"Marcador -> Jugador: {victorias_jugador} "
            f"Maquina: {victorias_maquina} Empates: {empates}"
        )
        jugar_de_nuevo = input("deseas jugar otra ronda? (S/N): ").strip()

print(
    f"fin del juego -> rondas: {ronda - 1} "
    f"Jugador: {victorias_jugador} Maquina: {victorias_maquina} Empates: {empates}"
)