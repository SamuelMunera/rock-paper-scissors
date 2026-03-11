def bienvenida():
    print("=== JUEGO PIEDRA, PAPEL O TIJERA ===")
    print("Empiezan con 5 vidas cada uno. ¡Pierde una vida quien pierda la ronda!\n")

def mostrar_estado(vidas_usuario, vidas_pc):
    print(f"Vidas -> Usuario: {vidas_usuario} | PC: {vidas_pc}")

def despedida(vidas_usuario):
    print("=== FIN DEL JUEGO ===")
    if vidas_usuario > 0:
        print("¡Felicidades! Ganaste el juego.")
    else:
        print("La PC ganó el juego. ¡Inténtalo de nuevo!")

