import pygame
import sys

# Inicializar pygame
pygame.init()

# Pantalla
ANCHO = 900
ALTO = 500
PANTALLA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("PONG Mejorado")

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AZUL = (0, 170, 255)

# Jugadores
player_width = 15
player_height = 90

player1 = pygame.Rect(20, ALTO//2 - player_height//2, player_width, player_height)
player2 = pygame.Rect(ANCHO - 40, ALTO//2 - player_height//2, player_width, player_height)

# Pelota
ball_size = 18
ball = pygame.Rect(ANCHO//2 - ball_size//2, ALTO//2 - ball_size//2, ball_size, ball_size)

ball_vel_x = 6
ball_vel_y = 6

vel_jugador = 6

# Puntuación
score1 = 0
score2 = 0
limite = 5

font = pygame.font.SysFont("Arial", 40)
big_font = pygame.font.SysFont("Arial", 80)


def reset_ball():
    ball.center = (ANCHO//2, ALTO//2)


def pantalla_game_over():
    PANTALLA.fill(NEGRO)
    texto = big_font.render("GAME OVER", True, AZUL)
    texto2 = font.render("Presiona ENTER para reiniciar", True, BLANCO)
    
    PANTALLA.blit(texto, (ANCHO//2 - texto.get_width()//2, ALTO//3))
    PANTALLA.blit(texto2, (ANCHO//2 - texto2.get_width()//2, ALTO//2))
    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                esperando = False


def reiniciar_juego():
    global score1, score2
    score1 = 0
    score2 = 0
    reset_ball()


clock = pygame.time.Clock()

# Bucle principal
while True:

    # EVENTOS
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # MOVIMIENTO DE JUGADORES
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player1.top > 0:
        player1.y -= vel_jugador
    if keys[pygame.K_s] and player1.bottom < ALTO:
        player1.y += vel_jugador
    if keys[pygame.K_UP] and player2.top > 0:
        player2.y -= vel_jugador
    if keys[pygame.K_DOWN] and player2.bottom < ALTO:
        player2.y += vel_jugador

    # MOVIMIENTO DE LA PELOTA
    ball.x += ball_vel_x
    ball.y += ball_vel_y

    # Rebote vertical
    if ball.top <= 0 or ball.bottom >= ALTO:
        ball_vel_y *= -1

    # Colisión con jugadores
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_vel_x *= -1

    # SUMAR PUNTOS
    if ball.left <= 0:
        score2 += 1
        reset_ball()

    if ball.right >= ANCHO:
        score1 += 1
        reset_ball()

    # GAME OVER
    if score1 >= limite or score2 >= limite:
        pantalla_game_over()
        reiniciar_juego()

    # DIBUJAR TODO
    PANTALLA.fill((20, 20, 20))

    pygame.draw.rect(PANTALLA, BLANCO, player1)
    pygame.draw.rect(PANTALLA, BLANCO, player2)
    pygame.draw.ellipse(PANTALLA, AZUL, ball)
    pygame.draw.aaline(PANTALLA, BLANCO, (ANCHO//2, 0), (ANCHO//2, ALTO))

    # Texto de puntaje
    marcador = font.render(f"{score1}    {score2}", True, BLANCO)
    PANTALLA.blit(marcador, (ANCHO//2 - marcador.get_width()//2, 20))

    pygame.display.flip()
    clock.tick(60)
