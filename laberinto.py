import pygame
import 

# Inicializar Pygame
pygame.init()

# Configuración de la ventana
ANCHO = 800
ALTO = 600
TITULO = "Laberinto"

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)

class ObjetoJuego:
    def __init__(self, x, y, ancho, alto, color):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.color = color
    
    def dibujar(self, ventana):
        pygame.draw.rect(ventana, self.color, self.rect)

class Jugador(ObjetoJuego):
    def __init__(self, x, y):
        super().__init__(x, y, 30, 30, AZUL)
        self.velocidad = 5
    
    def mover(self, teclas):
        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.velocidad
        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.velocidad
        if teclas[pygame.K_UP]:
            self.rect.y -= self.velocidad
        if teclas[pygame.K_DOWN]:
            self.rect.y += self.velocidad
        
        # Mantener al jugador dentro de la pantalla
        self.rect.clamp_ip(pygame.display.get_surface().get_rect())

class Pared(ObjetoJuego):
    def __init__(self, x, y, ancho, alto):
        super().__init__(x, y, ancho, alto, NEGRO)

def main():
    # Crear la ventana
    ventana = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO)
    reloj = pygame.time.Clock()

    # Crear objetos del juego
    jugador = Jugador(ANCHO//2, ALTO//2)
    paredes = [
        Pared(100, 100, 20, 400),
        Pared(300, 100, 20, 400),
        Pared(500, 100, 20, 400),
    ]

    # Bucle principal del juego
    ejecutando = True
    while ejecutando:
        # Manejo de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

        # Obtener estado del teclado
        teclas = pygame.key.get_pressed()
        
        # Actualizar
        jugador.mover(teclas)

        # Dibujar
        ventana.fill(BLANCO)
        jugador.dibujar(ventana)
        for pared in paredes:
            pared.dibujar(ventana)

        # Actualizar pantalla
        pygame.display.flip()
        reloj.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()