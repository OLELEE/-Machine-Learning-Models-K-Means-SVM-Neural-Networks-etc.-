import random
import numpy as np
import pygame
import sys
import math
import matplotlib.pyplot as plt
import networkx as nx
G = nx.DiGraph()
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
FILAS = 8
COLUMNAS = 8
JUGADOR =1
JUGADOR2=2
NUM = 100
COORDS = []

def dibujar_arbol_decisiones(G):
    pos = nx.spring_layout(G)  # Organiza los nodos de manera automática
    labels = nx.get_node_attributes(G, 'label')  # Obtener las etiquetas de los nodos (que incluyen la puntuación)
    nx.draw(G, pos, with_labels=True, labels=labels, node_size=3000,
            node_color='lightblue', font_size=10)
    plt.show()

def agregar_nodo_arbol(tablero, nodo_id, valor, puntuacion=None, parent=None):
    label = f'{valor}\nPunt: {puntuacion}' if puntuacion is not None else valor
    G.add_node(nodo_id, label=label)
    if parent is not None:
        G.add_edge(parent, nodo_id)
 

def termi (tablero):
    return checar_ganador(tablero,1) or checar_ganador(tablero,2) or len(obtener_lugares_validos(tablero)) == 0

def eval_total(total,jug):
    puntaje_total = 0
    ficha = 1
    if jug == 1:
        ficha =2
    if total.count(jug) == 4:
        puntaje_total += 100
    elif total.count(jug) == 3 and total.count(0) == 1:
        puntaje_total += 5
    elif total.count (jug) == 2 and total.count(0) == 2:
        puntaje_total += 2

    if total.count(ficha) == 3 and total.count(0) == 1:
        puntaje_total -=4
    return puntaje_total

def puntaje(tablero, jug):
    punt=0
    centro = [int(i) for i in list(tablero[:, COLUMNAS//2])]
    centro_cont = centro.count(jug)
    punt += centro_cont * 3

    for f in range(FILAS):
        filas = [int(i) for i in list(tablero[f, :])]
        for c in range (COLUMNAS-3):
            total = filas[c:c+4]
            punt += eval_total(total, jug)

    for c in range(COLUMNAS):
        columnas = [int(i) for i in list(tablero[:, c])]
        for f in range(FILAS-3):
            total = columnas[f:f+4]
            punt += eval_total(total, jug)

    for f in range (FILAS-3):
        for c in range(COLUMNAS-3):
            total = [tablero[f+i][c+i] for i in range(4)]
            punt += eval_total(total, jug)

    for f in range(FILAS-3):
        for c in range(COLUMNAS-3):
            total = [tablero[f+3-i][c+i] for i in range(4)]
            punt += eval_total(total, jug)
    return punt

def obtener_lugares_validos(tablero):
    arr = []
    for c in range(COLUMNAS):
        if loca_val(tablero,c):
            arr.append(c)
    return arr


def minmax(tablero, prof, alpha, beta, maxi, nodo_id=0, parent=None):
    # Inicializamos el nodo como MAX o MIN dependiendo de la fase
    agregar_nodo_arbol(tablero, nodo_id, 'MAX' if maxi else 'MIN', None, parent)

    lug_validos = obtener_lugares_validos(tablero)
    fin = checar_ganador(tablero, 1) or checar_ganador(tablero, 2) or len(lug_validos) == 0
    if prof == 0 or fin:
        puntuacion = puntaje(tablero, 2)
        agregar_nodo_arbol(tablero, nodo_id, 'MAX' if maxi else 'MIN', puntuacion, parent)
        return (None, puntuacion)

    if maxi:
        valor = -math.inf
        colu = random.choice(lug_validos)
        for col in lug_validos:
            fila = obtener_fila(tablero, col)
            copia_tablero = tablero.copy()
            soltar_pieza(copia_tablero, fila, col, 2)
            nuevo_id = nodo_id + 1
            nuevo = minmax(copia_tablero, prof - 1, alpha, beta, False, nuevo_id, nodo_id)
            if nuevo > valor:
                valor = nuevo
                colu = col
            alpha = max(alpha, valor)
            if alpha >= beta:
                break  # Poda
        agregar_nodo_arbol(tablero, nodo_id, 'MAX', valor, parent)
        return colu, valor
    else:
        valor = math.inf
        colu = random.choice(lug_validos)
        for col in lug_validos:
            fila = obtener_fila(tablero, col)
            copia_tablero = tablero.copy()
            soltar_pieza(copia_tablero, fila, col, 1)
            nuevo_id = nodo_id + 1
            nuevo = minmax(copia_tablero, prof - 1, alpha, beta, True, nuevo_id, nodo_id)
            if nuevo < valor:
                valor = nuevo
                colu = col
            beta = min(beta, valor)
            if alpha >= beta:
                break  # Poda
        agregar_nodo_arbol(tablero, nodo_id, 'MIN', valor, parent)
        return colu, valor


def imprim_mat(tablero):
    print(np.flip(tablero,0))

def bucle_filas_columnas(tablero,col,fil,jug,nf,nc,num):
    for c in range(col):
        for f in range(num,fil):
            if (tablero[f][c] == jug and tablero[f+nf][c+nc] == jug
                    and tablero[f+nf+nf][c+nc+nc] == jug
                    and tablero[f+nf+nf+nf][c+nc+nc+nc] == jug):
                COORDS.append(f)
                COORDS.append(c)
                COORDS.append(f+nf)
                COORDS.append(c+nc)
                COORDS.append(f+nf+nf)
                COORDS.append(c+nc+nc)
                COORDS.append(f+nf+nf+nf)
                COORDS.append(c+nc+nc+nc)
                return True

def checar_ganador(t, jug):
    #horizontal
    for i in range(4):
        if i == 0:
            if(bucle_filas_columnas(t,5,8,jug,0,1,0)): return True
        elif i == 1:
            if(bucle_filas_columnas(t,8,5,jug,1,0,0)): return True
        elif i == 2:
            if(bucle_filas_columnas(t,5,5,jug,1,1,0)): return True
        elif i == 3:
            if(bucle_filas_columnas(t,5,8,jug,-1,1,3)): return True

def obtener_fila(tablero, column):
    for f in range(FILAS):
        if tablero[f][column] == 0:
            return f

def loca_val(tablero,co):
    return tablero[FILAS-1][co] == 0

def soltar_pieza(tablero, fila, column, jug):
    tablero[fila][column] = jug

def dibujar_tab(tablero):
    for c in range(COLUMNAS):
        for f in range(FILAS):
            pygame.draw.rect(PANT, BLUE, (c*NUM, f*NUM+NUM, NUM, NUM))
            pygame.draw.circle(PANT, BLACK, (int(c*NUM+NUM/2), int(f*NUM+NUM+NUM/2)), (int(NUM/2 - 5)))

    for c in range(COLUMNAS):
        for f in range(FILAS):
            if tablero[f][c] == 1:
                pygame.draw.circle(PANT, RED, (int(c*NUM+NUM/2), ((FILAS+1)*NUM)-int(f*NUM+NUM/2)), (int(NUM/2 -5)))
            elif tablero[f][c] == 2:
                pygame.draw.circle(PANT,YELLOW, (int(c*NUM+NUM/2), ((FILAS+1)*NUM)-int(f*NUM+NUM/2)), (int(NUM/2 -5)))
    pygame.display.update()

def crear_tablero():
    tablero = np.zeros((FILAS, COLUMNAS))
    return tablero

tablero = crear_tablero()
game_over = False
pygame.init()
PANT = pygame.display.set_mode((COLUMNAS * NUM,(FILAS+1)*NUM))
dibujar_tab(tablero)
pygame.display.update()
fontM = pygame.font.SysFont("monospace", 75)
turno = random.randint(0, 1)
print ("REINICIO",turno)

while not game_over:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEMOTION:
            pygame.draw.rect(PANT, BLACK, (0,0, COLUMNAS * NUM, NUM))
            pox = event.pos[0]
            if turno == 0:
                pygame.draw.circle(PANT, RED, (pox, int(NUM/2)), (int(NUM/2 - 5)))

        pygame.display.update()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pygame.draw.rect(PANT, BLACK, (0,0, (COLUMNAS * NUM), NUM))
            if turno == 0:
                print(turno, ": Numero de turn")
                pox = event.pos[0]
                column = int(math.floor(pox/NUM))
                if loca_val(tablero,column):
                    fila = obtener_fila(tablero,column)
                    soltar_pieza(tablero,fila,column, 1)

                    if checar_ganador(tablero, 1):
                        label = fontM.render("GANA ROJO", 1, RED)
                        PANT.blit(label, (40, 10))
                        game_over = True

                    print(turno, ": Numero de turn2")
                    turno += 1
                    turno = turno % 2
                    print("1",turno)
                    imprim_mat(tablero)
                    dibujar_tab(tablero)

               # pygame.draw.circle(PANT, RED, (pox, int(NUM/2)), int(NUM/2-5))
    #JUEGA IA
    if turno == 1 and not game_over:
        column, puntaje_mm = minmax(tablero,6,-math.inf,math.inf, True)

        if loca_val(tablero,column):
            fila = obtener_fila(tablero,column)
            soltar_pieza(tablero,fila,column, 2)
            if checar_ganador(tablero, 2):
                label = fontM.render("GANA AMARILLO", 1, YELLOW)
                PANT.blit(label, (40, 10))
                game_over = True

            imprim_mat(tablero)
            print("w2",turno)
            dibujar_tab(tablero)
            turno += 1
            turno = turno % 2
    if game_over:
        pygame.time.wait(3000)
        dibujar_arbol_decisiones(G)
        print("COORDENADAS GANADORAS")
        print("{fila, columna}")
        print("{",COORDS[0], COORDS[1],"}")
        print("{",COORDS[2], COORDS[3],"}")
        print("{",COORDS[4], COORDS[5],"}")
        print("{",COORDS[6], COORDS[7],"}")
