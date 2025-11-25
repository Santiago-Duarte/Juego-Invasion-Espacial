import pygame
import random
import math
from pygame import mixer

# Inicializar Pygame
pygame.init()

# Crear la pantalla
pantalla = pygame.display.set_mode((800,600))

# titulo e Icono
pygame.display.set_caption("Invasión Espacial")
icono = pygame.image.load("assets/ovni.png")
pygame.display.set_icon(icono)
fondo = pygame.image.load("assets/Fondo.jpg")

# Agregar musica
mixer.music.load("assets/MusicaFondo.mp3")
mixer.music.play(-1)

# Variables del jugador
img_jugador = pygame.image.load("assets/cohete.png")
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

# Variables del enemigo
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 6

for e in range(cantidad_enemigos):


    img_enemigo.append(pygame.image.load("assets/enemigo.png"))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.4)
    enemigo_y_cambio.append(40)

# Variables de la bala
balas = []
img_bala = pygame.image.load("assets/bala.png")
bala_x = 0
bala_y = 500
balao_x_cambio = 0
bala_y_cambio = 2
bala_visible = False

# Texto final de juego
fuente_final = pygame.font.Font('freesansbold.ttf', 70)

def texto_final():
    mi_fuente_final = fuente_final.render("JUEGO TERMINADO", True, (255, 255, 255))
    pantalla.blit(mi_fuente_final, (60, 200))

# Puntaje
puntaje = 0
fuente = pygame.font.Font('freesansbold.ttf', 32)
texto_x = 10
texto_y = 10

# Funcion mostrar puntaje
def mostrar_puntaje(x, y):
    texto = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto, (x, y))

# Funcion jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

# Funcion jugador
def enemigo(x, y, ene):
    pantalla.blit(img_enemigo[ene], (x, y))

# Funcion dispara bala
def disparar_bala(x, y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala, (x + 16, y + 10))

# Funcion detectar colisiones
def hay_colision(x_1, y_1, x_2, y_2 ):
    distacia = math.sqrt(math.pow((x_1 - x_2), 2) + math.pow((y_1 - y_2), 2))
    if distacia < 27:
        return True
    else:
        return False

# Loop del juego
se_ejecuta = True
while se_ejecuta:

    # Imagen
    pantalla.blit(fondo, (0, 0))

    # Iterar eventos
    for event in pygame.event.get():

        # Evento cerrar
        if event.type == pygame.QUIT:
            se_ejecuta = False

        # Evento presionar teclas
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                jugador_x_cambio -= 0.5
            if event.key == pygame.K_RIGHT:
                jugador_x_cambio += 0.5
            if event.key == pygame.K_SPACE:
                sonido_bala = mixer.Sound('assets/disparo.mp3')
                sonido_bala.play()
                nueva_bala = {
                    "x" : jugador_x,
                    "y" : jugador_y,
                    "velocidad" : -5
                }
                balas.append(nueva_bala)

        # Evento soltar flechas
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    # Movimiento bala
    for bala in balas:
        bala["y"] += bala["velocidad"]
        pantalla.blit(img_bala, (bala["x"] + 16, bala["y"] + 10))
        if bala["y"] < 0:
            balas.remove(bala)


    # Modificar ubicacion del jugador
    jugador_x += jugador_x_cambio

    # Manter dentro de bordes al jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # Modificar ubicacion del enemigo
    for e in range(cantidad_enemigos):

        # fin del juego
        if enemigo_y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_y[k] = 1000
            texto_final()
            break

        enemigo_x[e] += enemigo_x_cambio[e]

        # Manter dentro de bordes al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.4
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.4
            enemigo_y[e] += enemigo_y_cambio[e]

        # colision
        for bala in balas:
            colision_bala_enemigo = hay_colision(enemigo_x[e], enemigo_y[e], bala["x"], bala["y"])
            if colision_bala_enemigo:
                sonido_colision = mixer.Sound("assets/Golpe.mp3")
                sonido_colision.play()
                balas.remove(bala)
                puntaje += 1
                enemigo_x[e] = random.randint(0, 736)
                enemigo_y[e] = random.randint(20, 200)
                break

        enemigo(enemigo_x[e], enemigo_y[e], e)

    # Movimiento bala
    if bala_y <= -64:
        bala_y = 500
        bala_visible = False
    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio


    jugador(jugador_x, jugador_y)

    mostrar_puntaje(texto_x, texto_y)

    # Actualizar
    pygame.display.update()
