def clasificar_jornada(horas_semanales):
    """Clasifica la jornada según el total de horas trabajadas en la semana."""
    if horas_semanales > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_horas_equipo(matriz_horas):
    """Calcula el total semanal y la clasificación de cada recurso."""
    resultados = []
    for fila in matriz_horas:
        nombre = fila[0]
        horas_dias = fila[1:]  # Lunes a Viernes
        total_horas = sum(horas_dias)
        clasificacion = clasificar_jornada(total_horas)
        resultados.append((nombre, total_horas, clasificacion))
    return resultados


def mostrar_reporte(resultados):
    """Muestra en consola el informe final por recurso."""
    print("=== REPORTE SEMANAL DE HORAS Y JORNADA ===")
    for nombre, total_horas, clasificacion in resultados:
        print(
            f"Recurso: {nombre} | Total horas: {total_horas} | "
            f"Jornada: {clasificacion}"
        )


def main():
    # Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Torres", 8, 8, 8, 8, 8],       # 40 -> Horario estándar
        ["Carlos Ruiz", 9, 8, 9, 8, 9],      # 43 -> Sobretiempo
        ["Sofía Gómez", 6, 7, 8, 7, 6],      # 34 -> Horario estándar
        ["Luis Pérez", 8, 8, 8, 8, 8.5],     # 40.5 -> Sobretiempo
    ]

    resultados = procesar_horas_equipo(matriz_horas)
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()