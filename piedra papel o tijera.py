import random

opciones = {
    1: "Piedra",
    2: "Papel",
    3: "Tijera",
}

victorias_jugador = 0
victorias_maquina = 0
empates = 0
ronda = 1
jugar_de_nuevo = "S"

while jugar_de_nuevo == "S" or jugar_de_nuevo == "s":
    print("1. Piedra 2. Papel 3. Tijera 4. Salir")
    entrada = input("Elige una opcion (1-4): ").strip()

    if not entrada.isdigit():
        print("Opcion invalida. Ingresa 1, 2 o 3.")
        continue

    eleccion_jugador = int(entrada)
    "piedra papel o tijera.py"

    if eleccion_jugador == 4:
        jugar_de_nuevo = "N"
    elif eleccion_jugador < 1 or eleccion_jugador > 3:
        print("Opcion invalida. Ingresa 1, 2 o 3.")
    else:
        eleccion_maquina = random.randint(1, 3)
        print(
            f"Tu elegiste: {eleccion_jugador} ({opciones[eleccion_jugador]}) | "
            f"Maquina eligio: {eleccion_maquina} ({opciones[eleccion_maquina]})"
        )

        if eleccion_jugador == eleccion_maquina:
            print("¡Empate en esta ronda!")
            empates += 1
        elif (
            (eleccion_jugador == 1 and eleccion_maquina == 3)
            or (eleccion_jugador == 2 and eleccion_maquina == 1)
            or (eleccion_jugador == 3 and eleccion_maquina == 2)
        ):
            print("¡Ganaste esta ronda!")
            victorias_jugador += 1
        else:
            print("¡Gana la maquina esta ronda!")
            victorias_maquina += 1

        ronda += 1
        print(
            f"Marcador -> Jugador: {victorias_jugador} | "
            f"Maquina: {victorias_maquina} | Empates: {empates}"
        )
        jugar_de_nuevo = input("¿Deseas jugar otra ronda? (S/N): ").strip()

print(
    f"Fin del juego -> Rondas: {ronda - 1} | "
    f"Jugador: {victorias_jugador} | Maquina: {victorias_maquina} | Empates: {empates}"
)