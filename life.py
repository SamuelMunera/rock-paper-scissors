from  options import obtener_nombre_opcion
from options import obtener_opcion_usuario
from rules import resultado_ronda


import random

def main():
    vidas_usuario = 5
    vidas_pc = 5

    while vidas_usuario > 0 and vidas_pc > 0:
        print(f"Vidas -> Usuario: {vidas_usuario} | PC: {vidas_pc}")

        opcion_usuario = obtener_opcion_usuario()
        opcion_pc = random.randint(1, 3)

        nombre_usuario = obtener_nombre_opcion(opcion_usuario)
        nombre_pc = obtener_nombre_opcion(opcion_pc)

        print(f"Tú elegiste: {nombre_usuario}")
        print(f"La PC eligió: {nombre_pc}")

        ganador = resultado_ronda(opcion_usuario, opcion_pc)

        if ganador == "empate":
            print("Resultado de la ronda: ¡Empate!\n")
        elif ganador == "usuario":
            vidas_pc -= 1
            print("Resultado de la ronda: ¡Ganaste esta ronda!\n")
        else:
            vidas_usuario -= 1
            print("Resultado de la ronda: La PC gana esta ronda.\n")
    return vidas_usuario


    

