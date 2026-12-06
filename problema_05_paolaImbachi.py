# FASE 4 - COMPONENTE PRÁCTICO
# PROBLEMA 5: GESTIÓN DE PROYECTOS Y TAREAS
# ESTUDIANTE: NURY PAOLA IMBACHI FIGUEROA


# Matriz de datos del proyecto:
# Columna 0: ID de Tarea
# Columna 1: Estado ("Completado", "Pendiente", "En Curso")
# Columna 2: Recurso Asignado
DATOS_PROYECTO = [
    [101, "Completado", "Ana"],
    [102, "Pendiente", "Luis"],
    [103, "En Curso", "Ana"],
    [104, "Pendiente", "Marta"]
]

# Índices correctos para acceder a las columnas de la matriz
INDICE_ESTADO = 1  # La columna 1 almacena el estado de la tarea
INDICE_RECURSO = 2 # La columna 2 almacena el recurso asignado

def contar_tareas_por_estado(matriz, estado_objetivo):
    """Cuenta cuántas tareas tienen un estado específico."""
    contador = 0
    for tarea in matriz:
        if tarea[INDICE_ESTADO] == estado_objetivo:
            contador += 1
    return contador

def obtener_asignacion_recurso(matriz):
    """Extrae la lista de recursos asignados a las tareas."""
    recursos = []
    for tarea in matriz:
        recursos.append(tarea[INDICE_RECURSO])
    return recursos

# Ejecución del programa
estado_buscado = "Pendiente"
conteo_pendientes = contar_tareas_por_estado(DATOS_PROYECTO, estado_buscado)
asignaciones = obtener_asignacion_recurso(DATOS_PROYECTO)

print(f"Número de tareas '{estado_buscado}': {conteo_pendientes}")
print(f"Asignación de recursos por tarea: {asignaciones}")