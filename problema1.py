matriz = [
    [101, 200, 10],
    [102, 50, 2],
    [103, 120, 5],
    [104, 300, 12],
    [105, 80, 1]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

for fila in matriz:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]

    resultado = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente, "- Compromiso:", resultado)