"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 5: Horas trabajadas por recurso durante la semana.

Formato de cada fila de la matriz:
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
"""

UMBRAL_HORAS = 40


def evaluar_jornada(fila):
    """
    Recibe una fila de la matriz y devuelve:
    - el nombre del recurso
    - el total de horas semanales
    - la clasificación de la jornada
    """
    nombre = fila[0]

    
    total = 0
    for i in range(1, len(fila)):
        total = total + fila[i]

   
    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 62)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 62)
    print(f"{'Recurso':<15}{'Total horas':<15}{'Clasificación'}")
    print("-" * 62)

    for fila in matriz:
        nombre, total, clasificacion = evaluar_jornada(fila)
        print(f"{nombre:<15}{total:<15}{clasificacion}")

    print("=" * 62)


def main():
    
    horas_equipo = [
        ["Carlos", 8, 9, 8, 9, 8],
        ["Laura", 8, 8, 8, 8, 8],
        ["Andrés", 7, 8, 6, 8, 7],
        ["Marta", 10, 9, 10, 8, 9],
    ]

    mostrar_informe(horas_equipo)


main()
