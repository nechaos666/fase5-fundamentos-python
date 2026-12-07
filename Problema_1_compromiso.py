# =====================================================================
# Nombre del estudiante: Alfredo Jesus Buendia Martinez
# Grupo: 213022_91
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código Fuente: Autoria propia
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# =====================================================================

def clasificar_compromiso(duracion, clics):
   #  Calcula la clasificación de compromiso de una sesion a partir de su duracion (en segundos) y numero de clics

    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz_sesiones):
    # Recorre la matriz de sesiones y muestra el informe con el ID del cliente y su clasificacion final de compromiso
    
    print("=" * 62)
    print("       INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 62)
    print(f"{'ID Cliente':<14} {'Duración (s)':<15} {'Clics':<10} {'Clasificación':<15}")
    print("-" * 62)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<14} {duracion:<15} {clics:<10} {clasificacion:<15}")

    print("=" * 62)


def main():
    sesiones = [
        ["CLI-001", 240, 12],  # Alto: duración > 180 y clics > 8
        ["CLI-002", 45, 5],    # Bajo: duración < 60
        ["CLI-003", 120, 6],   # Medio: caso intermedio
        ["CLI-004", 200, 2],   # Bajo: clics < 3
        ["CLI-005", 180, 8],   # Medio: valores límite (no supera > 180 ni > 8)
        ["CLI-006", 310, 15],  # Alto: duración > 180 y clics > 8
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()

# Pausa para que la ventana no se cierre sola como me paso al probar con CMD
# Despues no deja ver los resultados, eso no se quiere
input("\nPresione ENTER para salir...")