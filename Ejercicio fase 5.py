
# Problema 1: Evaluación del compromiso de sesiones de clientes

sesiones = [
    [101, 220, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 250, 6],
    [105, 40, 10]
]


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


def generar_informe(matriz):

    print("\n===== INFORME DE COMPROMISO DE CLIENTES =====")
    print("---------------------------------------------")
    print("ID del cliente\tNivel de compromiso")
    print("---------------------------------------------")

    for sesion in matriz:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente}\t\t{nivel}")

    print("---------------------------------------------")


generar_informe(sesiones)
