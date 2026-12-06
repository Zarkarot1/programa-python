"""Fase 5 - Evaluación Final POA (Fundamentos de Programación, 213022).

Problema 1: clasificación del compromiso de las sesiones de una plataforma
digital a partir de su duración y su número de clics.

Formato de cada fila de la matriz:
    [ID del cliente, duración de la sesión (segundos), número de clics]

Reglas:
    Alto  -> duración > 180 s  y  clics > 8
    Bajo  -> duración < 60 s   o  clics < 3
    Medio -> cualquier otro caso

La solución separa la entrada (la matriz), la lógica (la función que clasifica)
y la salida (el informe), con el fin de probar la clasificación sin depender de
la impresión en consola.

Autor: Rubén Dario Lozano Contreras
Grupo: 213022_974
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

# Umbrales definidos en el enunciado. Se usan constantes para evitar números
# repetidos dentro de las funciones y facilitar un cambio futuro.
DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3

# Matriz de ejemplo con siete sesiones, superior al mínimo de cinco. Incluye
# casos normales y de frontera; el comentario de cada fila indica el resultado
# esperado según las reglas.
MATRIZ_SESIONES: list[list[int]] = [
    [1001, 240, 12],   # Alto: 240 > 180 y 12 > 8
    [1002, 180, 9],    # Medio: 180 no es estrictamente mayor que 180
    [1003, 181, 8],    # Medio: 8 no es estrictamente mayor que 8
    [1004, 59, 10],    # Bajo: 59 es menor que 60
    [1005, 200, 2],    # Bajo: 2 es menor que 3
    [1006, 60, 3],     # Medio: justo en los límites inferiores
    [1007, 300, 20],   # Alto: 300 > 180 y 20 > 8
]


def clasificar_compromiso(duracion: int, clics: int) -> str:
    """Clasifica una sesión como 'Alto', 'Medio' o 'Bajo'.

    Recibe la duración y el número de clics, valida que sean enteros no
    negativos y aplica las reglas en orden: primero Alto, después Bajo y, si no
    cumple ninguno, Medio. Lanza ValueError si los datos no son válidos.
    """
    # Validación de tipos: se rechazan booleanos, textos y decimales.
    if isinstance(duracion, bool) or not isinstance(duracion, int):
        raise ValueError("La duración debe ser un número entero.")
    if isinstance(clics, bool) or not isinstance(clics, int):
        raise ValueError("El número de clics debe ser un número entero.")

    # Validación de signo: una duración o unos clics negativos no son válidos.
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y los clics no pueden ser negativos.")

    # Caso Alto: deben cumplirse las dos condiciones con operadores estrictos.
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"

    # Caso Bajo: basta con una de las dos condiciones, también estrictas.
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"

    # Caso residual: no es Alto ni Bajo. Cubre los límites exactos 180/8 y 60/3.
    return "Medio"


def validar_sesion(sesion: Sequence[int]) -> tuple[int, int, int]:
    """Valida una fila de la matriz y la devuelve como tupla de tres enteros.

    Comprueba que la fila tenga tres datos, que el identificador sea entero y
    que la duración y los clics sean válidos. Lanza ValueError si algo falla.
    """
    # La fila debe tener exactamente los tres datos del enunciado.
    if len(sesion) != 3:
        raise ValueError(
            f"La sesión debe tener 3 datos [ID, duración, clics]: {sesion!r}")

    # Se separan los datos en variables con nombre para facilitar la lectura.
    identificador, duracion, clics = sesion

    # El identificador también debe ser un entero no booleano.
    if isinstance(identificador, bool) or not isinstance(identificador, int):
        raise ValueError(f"El ID del cliente debe ser entero: {identificador!r}")

    # Se reutiliza la clasificación para validar duración y clics; si son
    # inválidos, esa llamada lanza el ValueError correspondiente.
    clasificar_compromiso(duracion, clics)

    return identificador, duracion, clics


def generar_informe(sesiones: Iterable[Sequence[int]]) -> list[tuple[int, str]]:
    """Recorre la matriz y devuelve una lista de pares (ID, clasificación).

    No imprime: solo transforma la matriz en los datos que después se formatean.
    """
    # Lista donde se acumulan los resultados de cada sesión.
    informe: list[tuple[int, str]] = []

    # Recorrido de la matriz fila por fila.
    for sesion in sesiones:
        # Validación y separación de los tres datos de la fila.
        identificador, duracion, clics = validar_sesion(sesion)

        # Clasificación de la sesión y almacenamiento del par ID-resultado.
        informe.append((identificador, clasificar_compromiso(duracion, clics)))

    return informe


def formatear_informe(informe: list[tuple[int, str]]) -> str:
    """Convierte la lista de resultados en el texto tabulado del informe.

    Incluye encabezado, una línea por sesión, una línea de cierre y el resumen
    con el total de sesiones por clasificación.
    """
    # Encabezado de la tabla.
    lineas = [
        "INFORME DE COMPROMISO DE SESIONES",
        "=" * 40,
        f"{'ID del cliente':<16}{'Clasificación':>16}",
        "-" * 40,
    ]

    # Una línea por cada par (ID, clasificación).
    for identificador, clasificacion in informe:
        lineas.append(f"{identificador:<16}{clasificacion:>16}")

    lineas.append("-" * 40)

    # Conteo de sesiones por clasificación mediante un diccionario.
    conteo: dict[str, int] = {}
    for _, clasificacion in informe:
        conteo[clasificacion] = conteo.get(clasificacion, 0) + 1

    # Resumen final en orden alfabético para que la salida sea estable.
    resumen = ", ".join(
        f"{clave}: {valor}" for clave, valor in sorted(conteo.items()))
    lineas.append(f"Total de sesiones: {len(informe)} | {resumen}")

    return "\n".join(lineas)


def main() -> None:
    """Punto de entrada: genera el informe de la matriz y lo imprime."""
    informe = generar_informe(MATRIZ_SESIONES)
    print(formatear_informe(informe))


# La guarda permite ejecutar el archivo directamente e importarlo desde las
# pruebas sin que main() se ejecute en la importación.
if __name__ == "__main__":
    main()
