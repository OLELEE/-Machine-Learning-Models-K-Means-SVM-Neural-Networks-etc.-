import numpy as np
import random
import copy

# Parámetros
TAM_POBLACION = 1000  # Población inicial
PROB_CRUZA = 1  # Probabilidad de cruza
PROB_MUTACION = 1  # Probabilidad de mutación
MAX_GENERACIONES = 1000  # Número máximo de generaciones

# Función para evaluar aptitud de un individuo (tablero)
def calcular_aptitud(individuo):  # Función de aptitud
    aptitud = 0
    for i in range(9):
        aptitud += len(set(individuo[i]))  # Filas
        aptitud += len(set(individuo[:, i]))  # Columnas
    return aptitud

# Inicialización de la población
def inicializar_poblacion(puzzle):  # Población
    poblacion = []
    for _ in range(TAM_POBLACION):
        individuo = copy.deepcopy(puzzle)  # Individuo
        for i in range(9):
            for j in range(9):
                if individuo[i][j] == 0:  # Cromosoma
                    individuo[i][j] = random.randint(1, 9)
        poblacion.append(individuo)
    return poblacion

# Selección: Torneo
def seleccionar_padres(poblacion):  # Selección
    torneo = random.sample(poblacion, 3)
    torneo.sort(key=calcular_aptitud, reverse=True)
    return torneo[0], torneo[1]

# Cruza entre dos padres para producir un hijo
def cruza(padre, madre):  # Cruza
    hijo = copy.deepcopy(padre)
    for i in range(9):
        if random.random() < PROB_CRUZA:  # Probabilidad de cruza
            hijo[i] = madre[i]  # Intercambio de filas
    return hijo

# Mutación en un hijo
def mutacion(individuo):  # Mutación
    if random.random() < PROB_MUTACION:  # Probabilidad de mutación
        i, j = random.randint(0, 8), random.randint(0, 8)
        individuo[i][j] = random.randint(1, 9)
    return individuo

# Algoritmo genético para resolver el Sudoku
def resolver_sudoku(puzzle):  # Función objetivo
    poblacion = inicializar_poblacion(puzzle)
    mejor_aptitud = 0
    
    for generacion in range(MAX_GENERACIONES):
        nueva_poblacion = []
        for _ in range(TAM_POBLACION // 2):
            padre, madre = seleccionar_padres(poblacion)
            hijo1 = cruza(padre, madre)
            hijo2 = cruza(madre, padre)
            hijo1 = mutacion(hijo1)
            hijo2 = mutacion(hijo2)
            nueva_poblacion.extend([hijo1, hijo2])
        
        # Convergencia: revisa si se ha encontrado la solución
        poblacion = sorted(nueva_poblacion, key=calcular_aptitud, reverse=True)
        mejor_individuo = poblacion[0]
        mejor_aptitud = calcular_aptitud(mejor_individuo)
        
        if mejor_aptitud == 162:  # 9 filas + 9 columnas, cada una debe tener valores únicos
            print(f"Solución encontrada en la generación {generacion}")
            return mejor_individuo
    
    print("No se encontró solución en el número máximo de generaciones.")
    return None

# Tablero de Sudoku con ceros en las posiciones a completar
puzzle = np.array([
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
])

# Llamada para resolver el Sudoku
solucion = resolver_sudoku(puzzle)
print("Tablero resuelto:")
print(solucion)
