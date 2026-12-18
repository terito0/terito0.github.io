import pygame
import random

pygame.init()

ventana = pygame.display.set_mode((500, 500))
fps = pygame.time.Clock()
fuente = pygame.font.Font(None, 30)

def comida ():

    posicion_random = random.randint(0,49)*10
    posicion_comida = [posicion_random, posicion_random]
    return posicion_comida



def prueba ():

    cabeza = [100, 50]
    cuerpo = [[100, 50], [90, 50], [80, 50]]
    direccion = "RIGHT"
    posicion_comida = comida()
    puntaje = 0

    ejecutando = True

    while ejecutando:

        for event in pygame.event.get():

            if event.type == pygame.QUIT: #cuando le demos a la X el juego termina

                ejecutando = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RIGHT:
                    direccion = "RIGHT"

                if event.key == pygame.K_LEFT:
                    direccion = "LEFT"

                if event.key == pygame.K_UP:
                    direccion = "UP"

                if event.key == pygame.K_DOWN:
                    direccion = "DOWN"

        if direccion == "RIGHT":
            cabeza [0] += 10

        if direccion == "LEFT":
            cabeza [0] -= 10

        if direccion == "UP":
            cabeza [1] -= 10

        if direccion == "DOWN":
            cabeza [1] += 10

        cuerpo.insert(0, list(cabeza))
        if cabeza == posicion_comida:
            posicion_comida = comida()
            puntaje += 1
            print (puntaje)

        else:
            cuerpo.pop()

        ventana.fill ((200, 50, 50))

        for pos in cuerpo:
            
            pygame.draw.rect(ventana, (60, 180, 75), pygame.Rect (pos[0], pos[1], 10, 10))


        pygame.draw.rect(ventana, (169, 6, 6), pygame.Rect(posicion_comida [0], posicion_comida [1], 10, 10))
        texto = fuente.render(str(puntaje), 0, (250, 250, 250))
        ventana.blit(texto, (450, 20))

        if puntaje < 10:
            fps.tick(10)

        if puntaje >= 10:
            fps.tick(20)

        if cabeza[0] <= 0 or cabeza[0] >= 500:
            ejecutando = False

        if cabeza[1] <= 0 or cabeza[1] >= 500:
            ejecutando = False

        pygame.display.flip()

prueba()