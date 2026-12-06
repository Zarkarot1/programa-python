"""Fase 5 - Evaluación Final POA (Fundamentos de Programación, 213022).

Problema 1: clasificación del compromiso de las sesiones de una plataforma
digital a partir de su duración y su número de clics.

Formato de cada fila de la matriz:
    [ID del cliente, duración de la sesión (segundos), número de clics]

Reglas:
    Alto  -> duración > 180 s  y  clics > 8
    Bajo  -> duración < 60 s   o  clics < 3
    Medio -> cualquier otro caso

Yo elegí este problema porque me permite mostrar, en un solo programa, una
matriz, una función de clasificación, condicionales, un ciclo, validación de
datos y pruebas de casos límite. Esas son las estructuras que el curso evalúa
en la Fase 5.

Mi idea central fue separar tres responsabilidades: la entrada (la matriz), la
lógica (la función que clasifica) y la salida (el informe). Así puedo probar la
clasificación sin depender de la impresión en consola.

Autor: Rubén Dario Lozano Contreras
Grupo: 213022_974
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

# Yo fijé estos cuatro umbrales como constantes para no repetir números
# "mágicos" dentro de las funciones. Si el enunciado cambiara, solo tendría
# que modificar estas líneas y no toda la lógica.
DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3

# Armé esta matriz con siete sesiones, aunque el problema solo exige cinco.
# Elegí estos datos a propósito para tener casos normales y casos de frontera:
# los límites exactos son los que suelen fallar cuando se usan >= o <= por
# error. Cada comentario de la derecha explica el resultado que espero.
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
    """Clasifico una sesión como 'Alto', 'Medio' o 'Bajo'.

    Yo recibo los dos datos que definen el compromiso y aplico las reglas en
    este orden: primero busco el caso Alto, después el Bajo y, si no cumple
    ninguno, devuelvo Medio. También rechazo los datos que no sean enteros no
    negativos, porque una duración o unos clics negativos no tienen sentido.
    """
    # Primero valido el tipo y el signo de la duración. Uso isinstance y no
    # comparo directamente, para que un texto o un decimal no se cuele.
    if isinstance(duracion, bool) or not isinstance(duracion, int):
        raise ValueError("La duración debe ser un número entero.")
    # Hago lo mismo con los clics: deben ser un entero, no un booleano ni un
    # número con decimales.
    if isinstance(clics, bool) or not isinstance(clics, int):
        raise ValueError("El número de clics debe ser un número entero.")
    # Si alguno es negativo, detengo el proceso antes de clasificar.
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y los clics no pueden ser negativos.")

    # Caso Alto: se tienen que cumplir las dos condiciones al mismo tiempo.
    # Por eso uso "and" y los operadores estrictos ">".
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"

    # Caso Bajo: basta con que se cumpla una de las dos condiciones. Por eso
    # uso "or" y los operadores estrictos "<".
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"

    # Si llegué hasta aquí, no fue Alto ni Bajo: por definición, es Medio.
    # Este "return" también cubre los límites exactos 180/8 y 60/3.
    return "Medio"


def validar_sesion(sesion: Sequence[int]) -> tuple[int, int, int]:
    """Valido una fila de la matriz y la devuelvo como una tupla de tres datos.

    Yo separé esta validación de la clasificación porque una fila puede tener
    un error de forma (por ejemplo, dos columnas en lugar de tres) y quiero un
    mensaje distinto para ese caso.
    """
    # Compruebo que la fila tenga exactamente los tres datos del enunciado.
    if len(sesion) != 3:
        raise ValueError(
            f"La sesión debe tener 3 datos [ID, duración, clics]: {sesion!r}")

    # Desempaqueto la fila en tres variables con nombres claros. Así el resto
    # de la función se lee como una frase.
    identificador, duracion, clics = sesion

    # El ID del cliente también debe ser un entero; no acepto texto ni booleanos.
    if isinstance(identificador, bool) or not isinstance(identificador, int):
        raise ValueError(f"El ID del cliente debe ser entero: {identificador!r}")

    # Reutilizo la función de clasificación para validar duración y clics.
    # Si esos dos datos son inválidos, esta llamada lanza el ValueError.
    clasificar_compromiso(duracion, clics)

    # Si llegué hasta aquí, la fila es válida: la devuelvo ya normalizada.
    return identificador, duracion, clics


def generar_informe(sesiones: Iterable[Sequence[int]]) -> list[tuple[int, str]]:
    """Recorro la matriz y devuelvo una lista de pares (ID, clasificación).

    Yo uso esta función como puente entre la matriz y la presentación: aquí no
    imprimo nada, solo construyo los datos que después se formatean.
    """
    # Creo una lista vacía donde voy a guardar cada resultado.
    informe: list[tuple[int, str]] = []

    # Recorro la matriz fila por fila con un ciclo for.
    for sesion in sesiones:
        # Valido la fila y obtengo sus tres datos ya separados.
        identificador, duracion, clics = validar_sesion(sesion)

        # Clasifico la sesión con la función que contiene las reglas y guardo
        # el par (ID, clasificación) dentro de la lista.
        informe.append((identificador, clasificar_compromiso(duracion, clics)))

    # Devuelvo la lista completa para que otra función la pueda formatear.
    return informe


def formatear_informe(informe: list[tuple[int, str]]) -> str:
    """Convierto la lista de resultados en el texto tabulado del informe.

    Yo dejé aquí todo lo relacionado con la presentación: encabezados, líneas
    separadoras, filas y resumen final. Así la lógica de clasificación queda
    libre de detalles de formato.
    """
    # Empiezo con el título, una línea de iguales y los encabezados de la tabla.
    lineas = [
        "INFORME DE COMPROMISO DE SESIONES",
        "=" * 40,
        f"{'ID del cliente':<16}{'Clasificación':>16}",
        "-" * 40,
    ]

    # Recorro los pares (ID, clasificación) y agrego una línea por cada sesión.
    for identificador, clasificacion in informe:
        lineas.append(f"{identificador:<16}{clasificacion:>16}")

    # Cierro la tabla con otra línea separadora.
    lineas.append("-" * 40)

    # Cuento cuántas sesiones hay de cada clasificación. Uso un diccionario
    # porque no sé de antemano cuántas claves distintas van a aparecer.
    conteo: dict[str, int] = {}
    for _, clasificacion in informe:
        conteo[clasificacion] = conteo.get(clasificacion, 0) + 1

    # Armo el resumen en orden alfabético para que la salida sea estable.
    resumen = ", ".join(
        f"{clave}: {valor}" for clave, valor in sorted(conteo.items()))
    lineas.append(f"Total de sesiones: {len(informe)} | {resumen}")

    # Uno todas las líneas con saltos de línea y devuelvo el texto final.
    return "\n".join(lineas)


def main() -> None:
    """Punto de entrada: genero el informe de la matriz y lo imprimo."""
    # Genero la lista de resultados a partir de la matriz que definí arriba.
    informe = generar_informe(MATRIZ_SESIONES)

    # Formateo esos resultados y los muestro en la consola.
    print(formatear_informe(informe))


# Esta guarda hace que el programa se ejecute solo cuando lo llamo directamente
# y no cuando otro archivo lo importa (por ejemplo, desde las pruebas).
if __name__ == "__main__":
    main()
