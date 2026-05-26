# Problema 5: Cálculo de horas semanales y clasificación de jornada

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
MATRIZ_HORAS = [
    ["Ana García", 8, 9, 8, 7, 8],
    ["Luis Pérez", 10, 9, 10, 8, 9],
    ["Marta López", 7, 8, 7, 8, 7],
    ["Carlos Ruiz", 9, 9, 9, 9, 9]
]

UMBRAL_HORAS = 40

def calcular_jornada(recurso):
    nombre = recurso[0]
    horas_totales = sum(recurso[1:])  # suma de lunes a viernes
    
    if horas_totales > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    
    return nombre, horas_totales, clasificacion

def generar_informe(matriz):
    print(" Informe Semanal de Horas")
    print("-" * 40)
    for recurso in matriz:
        nombre, horas_totales, clasificacion = calcular_jornada(recurso)
        print(f"{nombre}: {horas_totales} horas → {clasificacion}")

# Ejecutar informe
generar_informe(MATRIZ_HORAS)
