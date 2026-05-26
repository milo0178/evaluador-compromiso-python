# evaluador_compromiso.py
# Fase 5 - POA - Milton Pabón

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(sesiones):
    print("=== INFORME DE NIVEL DE COMPROMISO ===")
    print("ID Cliente | Duración(s) | Clics | Clasificación")
    print("-" * 50)
    
    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<10} | {duracion:<11} | {clics:<5} | {clasificacion}")

# Datos Iniciales: Matriz con 5 filas [ID, Duración, Clics]
matriz_sesiones = [
    [101, 200, 12],  # Alto: >180s y >8 clics
    [102, 45, 2],   # Bajo: <60s
    [103, 120, 5],  # Medio: demás casos
    [104, 300, 15], # Alto: >180s y >8 clics
    [105, 90, 1]    # Bajo: <3 clics
]

# Ejecutar el programa
if __name__ == "__main__":
    generar_informe(matriz_sesiones)
    input("\nPresiona Enter para salir...")