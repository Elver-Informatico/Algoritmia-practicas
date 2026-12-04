# Práctica 3: Programación Dinámica - Algoritmos Recursivos - Monte Carlo
# Algoritmia y Estructuras de Datos Avanzadas - Curso 2026-2027

import math
import random

# =============================================================================
# I. Alineamiento de Proteínas
# =============================================================================

# I.A Alineamiento Global: Needleman-Wunsch

def needleman_wunsch_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    """
    Construye y devuelve la matriz completa de programación dinámica para el 
    alineamiento global de dos secuencias mediante el algoritmo Needleman-Wunsch.

    La matriz resultante tiene dimensiones (len(seq2) + 1) x (len(seq1) + 1), 
    donde seq1 se desarrolla a lo largo de las columnas y seq2 a lo largo de las filas.

    :param seq1: Primera secuencia a alinear (desarrollada en columnas).
    :param seq2: Segunda secuencia a alinear (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia de caracteres.
    :param mismatch: Penalización por diferencia de caracteres.
    :param gap: Penalización por introducción de hueco (gap).
    :return: Matriz de programación dinámica (lista de listas de enteros).
    """
    m = len(seq1)
    n = len(seq2)
    V = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    # inicializacion
    for i in range(m + 1):
        V[i][0] = i * gap
    for j in range(n + 1):
        V[0][j] = j * gap

    # rellenado
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            score = match if seq1[i-1] == seq2[j-1] else mismatch

            # Evaluar tres opciones:
            diagonal = V[i-1][j-1] + score    # Alineacion\Sustitucion
            arriba = V[i-1][j] + gap          # Hueco en Y
            izquierda = V[i][j-1] + gap       # Hueco en X

            V[i][j] = max(diagonal, arriba, izquierda)

    return V

def needleman_wunsch_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:
    """
    Reconstruye las secuencias alineadas globalmente y calcula el score total a partir 
    de la matriz de programación dinámica de Needleman-Wunsch mediante backtracking.

    El backtracking comienza en la esquina inferior derecha (len(seq2), len(seq1)) y 
    recorre la matriz hasta la esquina superior izquierda (0, 0). 
    En la estructura de la matriz, seq1 se desarrolla en columnas y seq2 en filas.

    :param matrix: Matriz de programación dinámica previamente calculada.
    :param seq1: Primera secuencia original (desarrollada en columnas).
    :param seq2: Segunda secuencia original (desarrollada en filas).
    :param match: Puntuación acordada para una coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Tupla con (aligned_seq1, aligned_seq2, total_score).
    """
    out_X = ""
    out_Y = ""
    i = len(seq1)
    j = len(seq2)

    while i > 0 or j > 0:
        if i > 0 and j > 0:
            score = match if seq1[i-1] == seq2[j-1] else mismatch

            diagonal = matrix[i-1][j-1] + score
            arriba = matrix[i-1][j] + gap
            izquierda = matrix[i][j-1] + gap
            current = matrix[i][j]

            if diagonal == current:
                out_X = seq1[i-1] + out_X
                out_Y = seq2[j-1] + out_Y
                i -= 1
                j -= 1
            elif arriba == current:
                out_X = seq1[i-1] + out_X
                out_Y = "-" + out_Y
                i -= 1
            elif izquierda == current:
                out_X = "-" + out_X
                out_Y = seq2[j-1] + out_Y
                j -= 1

        elif i == 0:
            out_X = "-" + out_X
            out_Y = seq2[j-1] + out_Y
            j -= 1
        elif j == 0:
            out_X = seq1[i-1] + out_X
            out_Y = "-" + out_Y
            i -= 1

    return (out_X, out_Y, matrix[len(seq1)][len(seq2)])

# I.B Alineamiento Local: Smith-Waterman

def smith_waterman_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    """
    Construye y devuelve la matriz de programación dinámica para el alineamiento 
    local de dos secuencias mediante el algoritmo Smith-Waterman.

    Aplica inicialización a ceros en los bordes (primera fila y primera columna) 
    y truncamiento a cero en cada celda para evitar valores negativos. 
    La matriz tiene dimensiones (len(seq2) + 1) x (len(seq1) + 1), donde seq1 se 
    desarrolla a lo largo de las columnas y seq2 a lo largo de las filas.

    :param seq1: Primera secuencia a alinear (desarrollada en columnas).
    :param seq2: Segunda secuencia a alinear (desarrollada en filas).
    :param match: Puntuación por coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Matriz de programación dinámica local (lista de listas de enteros).
    """
    m = len(seq1)
    n = len(seq2)

    # Matriz de dimensiones (m + 1) x (n + 1) inicializada a ceros
    matrix: List[List[int]] = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            score = match if seq1[i - 1] == seq2[j - 1] else mismatch

            diagonal = matrix[i - 1][j - 1] + score
            arriba = matrix[i - 1][j] + gap
            izquierda = matrix[i][j - 1] + gap

            matrix[i][j] = max(0, diagonal, arriba, izquierda)

    return matrix

def smith_waterman_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:
    """
    Reconstruye el alineamiento local óptimo y su puntuación a partir de la matriz 
    de Smith-Waterman mediante backtracking.

    Localiza el valor máximo global en la matriz y realiza el backtracking hasta 
    alcanzar una celda con valor 0. En la matriz, seq1 se desarrolla en columnas 
    y seq2 en filas.

    :param matrix: Matriz de programación dinámica local previamente calculada.
    :param seq1: Primera secuencia original (desarrollada en columnas).
    :param seq2: Segunda secuencia original (desarrollada en filas).
    :param match: Puntuación por coincidencia.
    :param mismatch: Penalización por diferencia.
    :param gap: Penalización por hueco.
    :return: Tupla con (sub_seq1, sub_seq2, max_score).
    """
    m = len(seq1)
    n = len(seq2)

    if m == 0 or n == 0 or not matrix:
        return ("", "", 0)

    # 1. Buscar el primer máximo absoluto en la matriz
    max_score = 0
    best_i = 0
    best_j = 0

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if matrix[i][j] > max_score:
                max_score = matrix[i][j]
                best_i = i
                best_j = j

    if max_score == 0:
        return ("", "", 0)

    # 2. Backtracking desde (best_i, best_j) hasta alcanzar un 0
    sub_seq1: List[str] = []
    sub_seq2: List[str] = []

    i = best_i
    j = best_j

    while i > 0 and j > 0 and matrix[i][j] > 0:
        current = matrix[i][j]
        score = match if seq1[i - 1] == seq2[j - 1] else mismatch

        diagonal = matrix[i - 1][j - 1] + score
        arriba = matrix[i - 1][j] + gap
        izquierda = matrix[i][j - 1] + gap

        # Prioridad de desempate: diagonal > arriba > izquierda
        if current == diagonal and matrix[i - 1][j - 1] >= 0:
            sub_seq1.append(seq1[i - 1])
            sub_seq2.append(seq2[j - 1])
            i -= 1
            j -= 1
        elif current == arriba and matrix[i - 1][j] >= 0:
            sub_seq1.append(seq1[i - 1])
            sub_seq2.append("-")
            i -= 1
        elif current == izquierda and matrix[i][j - 1] >= 0:
            sub_seq1.append("-")
            sub_seq2.append(seq2[j - 1])
            j -= 1
        else:
            break

    sub_seq1.reverse()
    sub_seq2.reverse()

    return ("".join(sub_seq1), "".join(sub_seq2), max_score)

# =============================================================================
# II. Optimización de Rutas en una Cuadrícula
# =============================================================================

# II.A Recursividad Ingenua (Enfoque de Fuerza Bruta)

def min_path_recursive(grid: list[list[int]], i: int, j: int) -> int:
    """
    Calcula el coste mínimo para alcanzar la celda (i, j) desde el origen (0, 0) 
    utilizando una estrategia recursiva pura (fuerza bruta sin memoización).

    :param grid: Matriz rectangular de costes numéricos enteros.
    :param i: Índice de la fila de la celda destino.
    :param j: Índice de la columna de la celda destino.
    :return: Coste acumulado mínimo para llegar a la celda (i, j).
    """
    if i==0 and j==0:
        return grid[0][0]
    elif i==0:
        return grid[0][j] + min_path_recursive(grid,0,j-1)
    elif j==0:
        return grid[i][0] + min_path_recursive(grid,i-1,0)
    else:
        return grid[i][j] + min(min_path_recursive(grid,i-1,j),min_path_recursive(grid,i,j-1))

# II.B Programación Dinámica (Enfoque Bottom-Up)

def min_path_dp(grid: list[list[int]]) -> tuple[int, list[list[int]]]:
    """
    Calcula el coste mínimo para ir desde la celda (0, 0) hasta (N-1, M-1) 
    mediante programación dinámica ascendente (bottom-up).

    :param grid: Matriz de costes de dimensiones N x M.
    :return: Tupla con el coste mínimo global (int) y la matriz dp de costes acumulados.
    """
    m = len(grid)
    n = len(grid[0])

    dp = [[0 for _ in range(n)] for _ in range(m)]

    dp[0][0] = grid[0][0]

    for i in range(1, m):
        dp[i][0] = grid[i][0] + dp[i-1][0]
    for j in range(1, n):
        dp[0][j] = grid[0][j] + dp[0][j-1]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

    return (dp[m-1][n-1], dp)

# II.C Reconstrucción de la Ruta Óptima

def get_optimal_path(grid: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    """
    Reconstruye la secuencia exacta de coordenadas (0, 0) ... (N-1, M-1) que forman 
    el camino de coste mínimo en la cuadrícula.

    Invoca internamente a min_path_dp(grid) para generar la matriz de costes acumulados.

    :param grid: Matriz original de costes.
    :return: Tupla con el coste total mínimo y la lista de coordenadas (i, j) de la ruta.
    """
    min_cost, dp = min_path_dp(grid)
    m = len(grid)
    n = len(grid[0])

    path: list[tuple[int, int]] = []
    i = m - 1
    j = n - 1

    while i > 0 or j > 0:
        path.append((i, j))
        if i == 0:
            j -= 1
        elif j == 0:
            i -= 1
        else:
            if dp[i - 1][j] <= dp[i][j - 1]:
                i -= 1
            else:
                j -= 1

    path.append((0, 0))
    path.reverse()

    return (min_cost, path)

# =============================================================================
# III. Simulación de Movimiento y Difusión mediante Caminata Aleatoria (Random Walk)
# =============================================================================

# III.A El comportamiento de una partícula individual

def simulate_single_walk(steps: int) -> tuple[float, float, float]:
    """
    Simula la trayectoria bidimensional de una sola partícula que parte desde el origen (0.0, 0.0) 
    y da un número determinado de pasos en direcciones aleatorias uniformes [0, 2*pi).

    :param steps: Número de pasos a simular.
    :return: Tupla con la posición final (x, y) y la distancia euclidiana final al origen.
    """
    x = 0.0
    y = 0.0

    for _ in range(steps):
        angle = random.uniform(0, 2 * math.pi)
        x += math.cos(angle)
        y += math.sin(angle)

    distance = math.hypot(x, y)
    return (x, y, distance)

# III.B El enfoque de Monte Carlo y la Ley de Difusión

def monte_carlo_diffusion_simulation(num_particles: int, num_steps: int) -> float:
    """
    Aplica el método de Monte Carlo simulando un conjunto masivo de partículas independientes 
    para calcular la Distancia Cuadrática Media (R^2).

    :param num_particles: Número total de partículas independientes a simular.
    :param num_steps: Número de pasos por caminata.
    :return: Valor de la Distancia Cuadrática Media (R^2).
    """
    total_sq_distance = 0.0
    for _ in range(num_particles):
        _, _, distance = simulate_single_walk(num_steps)
        total_sq_distance += distance ** 2

    return total_sq_distance / num_particles

# III.C Confinamiento y barreras absorbentes

def simulate_particle_with_barrier(steps: int, max_radius: float) -> bool:
    """
    Simula la caminata paso a paso de una partícula evaluando en cada paso si supera 
    un radio límite (barrera absorbente).

    :param steps: Número máximo de pasos.
    :param max_radius: Radio límite de la barrera desde el origen.
    :return: True si la partícula cruza la barrera en algún paso, False en caso contrario.
    """
    x = 0.0
    y = 0.0
    max_radius_sq = max_radius ** 2

    for _ in range(steps):
        angle = random.uniform(0, 2 * math.pi)
        x += math.cos(angle)
        y += math.sin(angle)

        # Comparamos distancias al cuadrado para evitar raíces cuadradas en cada iteración
        if (x * x + y * y) > max_radius_sq:
            return True

    return False

def calculate_escape_probability(num_particles: int, num_steps: int, max_radius: float) -> float:
    """
    Estima la probabilidad de escape de un conjunto de partículas en presencia 
    de una barrera absorbente mediante el método de Monte Carlo.

    :param num_particles: Número de partículas a simular.
    :param num_steps: Número máximo de pasos por partícula.
    :param max_radius: Radio de la barrera absorbente.
    :return: Probabilidad de escape expresada en el intervalo [0.0, 1.0].
    """
    if num_particles <= 0:
        return 0.0

    escaped_count = 0
    for _ in range(num_particles):
        if simulate_particle_with_barrier(num_steps, max_radius):
            escaped_count += 1

    return escaped_count / num_particles
