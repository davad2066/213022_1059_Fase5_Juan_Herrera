"""
Nombre del estudiante: Juan David Herrera Gómez
Grupo: 213022_1059
Programa: Ingeniería de Sistemas - Fundamentos de Programación
Código Fuente: autoría propia
Problema 5: Horas trabajadas por recurso.
"""

# ===== CONSTANTES =====
UMBRAL_HORAS = 40                       # Más de 40 h semanales = sobretiempo
CANTIDAD_RECURSOS = 4
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
MAX_HORAS_DIA = 24                      # Un día no puede tener más de 24 horas
CLASIF_SOBRETIEMPO = "Sobretiempo"
CLASIF_ESTANDAR = "Horario estándar"

# Datos de ejemplo (opción 2 del menú)
DATOS_EJEMPLO = [
    ["Ana",    8,  9,  8, 10,  9],      # 44 h -> Sobretiempo
    ["Carlos", 8,  8,  8,  8,  8],      # 40 h -> Horario estándar (caso límite)
    ["Diana",  7,  8,  6,  8,  9],      # 38 h -> Horario estándar
    ["Luis",  10, 10,  9,  9,  8],      # 46 h -> Sobretiempo
]


# ===== ENTRADA DE DATOS CON VALIDACIÓN =====
def pedir_opcion_menu():
    """Muestra el menú y repite hasta que el usuario escriba 1 o 2."""
    print("=== Control de horas semanales del equipo ===")
    print("1. Ingresar los datos por teclado")
    print("2. Usar datos de ejemplo")
    while True:
        opcion = input("Elija una opción (1 o 2): ").strip()
        if opcion in ("1", "2"):
            return opcion
        print("Error: opción no válida. Escriba solamente 1 o 2.")


def pedir_nombre(mensaje):
    """Pide un nombre que no esté vacío y que contenga al menos una letra."""
    while True:
        nombre = input(mensaje).strip()
        if not nombre:
            print("Error: el nombre no puede estar vacío.")
        elif not any(c.isalpha() for c in nombre):
            print("Error: el nombre debe contener letras.")
        else:
            return nombre


def pedir_horas(mensaje):
    """Pide horas entre 0 y 24 (acepta decimales). Repite si el dato es inválido."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")  # acepta 7,5 y 7.5
        try:
            horas = float(texto)
        except ValueError:
            print("Error: debe escribir un número (sin letras ni símbolos). Intente de nuevo.")
            continue

        if horas != horas or horas in (float("inf"), float("-inf")):
            print("Error: valor no válido. Intente de nuevo.")
        elif horas < 0 or horas > MAX_HORAS_DIA:
            print(f"Error: las horas deben estar entre 0 y {MAX_HORAS_DIA}. Intente de nuevo.")
        else:
            return horas


def leer_matriz():
    """Llena por teclado la matriz [Nombre, Lun, Mar, Mié, Jue, Vie]."""
    matriz = []
    for i in range(CANTIDAD_RECURSOS):
        print(f"\n--- Recurso {i + 1} de {CANTIDAD_RECURSOS} ---")
        fila = [pedir_nombre("Nombre del recurso: ")]
        for dia in DIAS:
            fila.append(pedir_horas(f"  Horas trabajadas el {dia}: "))
        matriz.append(fila)
    return matriz


# ===== LÓGICA DE NEGOCIO =====
def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de un recurso.

    Parámetros:
        fila (list): [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    Retorna:
        float | int: total de horas semanales.
    """
    total = 0
    for horas in fila[1:]:      # fila[1:] omite el nombre
        total += horas
    return total


def clasificar_jornada(total):
    """Clasifica la jornada: mayor a 40 h es 'Sobretiempo'; 40 o menos es 'Horario estándar'."""
    if total > UMBRAL_HORAS:
        return CLASIF_SOBRETIEMPO
    return CLASIF_ESTANDAR


def procesar_recurso(fila):
    """Calcula el total de horas y la clasificación de un recurso.

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = calcular_total_horas(fila)
    return total, clasificar_jornada(total)


# ===== SALIDA =====
def formatear_horas(total):
    """Devuelve el total como texto: '28 h' si es entero o '28.5 h' si tiene decimales."""
    if total == int(total):
        return f"{int(total)} h"
    return f"{total:.1f} h"


def mostrar_informe(matriz):
    """Recorre la matriz e imprime nombre, total de horas y clasificación."""
    print("\n=== Informe semanal de horas ===")
    print(f"{'Recurso':<15}{'Total horas':>12}   Clasificación")
    print("-" * 46)
    for fila in matriz:
        total, clasificacion = procesar_recurso(fila)
        print(f"{fila[0]:<15}{formatear_horas(total):>12}   {clasificacion}")


def main():
    """Flujo principal del programa."""
    opcion = pedir_opcion_menu()
    if opcion == "1":
        matriz = leer_matriz()
    else:
        matriz = DATOS_EJEMPLO
    mostrar_informe(matriz)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma cancelado por el usuario.")