import pygame
import random
import sys
import os

pygame.init()

ANCHO = 800
ALTO = 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Dinosaurio")

BLANCO = (30, 30, 30)
NEGRO = (220, 220, 220)
GRIS = (150, 150, 150)

reloj = pygame.time.Clock()
FPS = 60

fuente = pygame.font.Font(None, 36)
fuente_grande = pygame.font.Font(None, 60)

ASSETS_PATH = "assets/sprites/"

spritesheet = pygame.image.load(os.path.join(ASSETS_PATH, "spritesheet.png")).convert_alpha()

# Invertir colores para modo noche
spritesheet_invertido = pygame.Surface(spritesheet.get_size(), pygame.SRCALPHA)
for x in range(spritesheet.get_width()):
    for y in range(spritesheet.get_height()):
        r, g, b, a = spritesheet.get_at((x, y))
        spritesheet_invertido.set_at((x, y), (255-r, 255-g, 255-b, a))
spritesheet = spritesheet_invertido

def extraer_sprite(x, y, ancho, alto):
    superficie = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    superficie.blit(spritesheet, (0, 0), pygame.Rect(x, y, ancho, alto))
    return superficie

dino_left = extraer_sprite(1854, 2, 88, 94)
dino_right = extraer_sprite(1942, 2, 88, 94)
dino_standing = extraer_sprite(1678, 2, 88, 94)
dino_agachado_1 = extraer_sprite(2206, 36, 118, 60)
dino_agachado_2 = extraer_sprite(2324, 36, 118, 60)

cactus_1 = extraer_sprite(652, 2, 50, 100)
cactus_3 = extraer_sprite(850, 2, 102, 100)

pajaro_1 = extraer_sprite(260, 2, 92, 80)
pajaro_2 = extraer_sprite(352, 2, 92, 80)

cloud = extraer_sprite(166, 2, 92, 27)
horizon = extraer_sprite(2, 104, 2400, 24)

numeros = {
    '0': extraer_sprite(1294, 2, 18, 21),
    '1': extraer_sprite(1316, 2, 16, 21),
    '2': extraer_sprite(1316, 2, 16, 21),
    '3': extraer_sprite(1354, 2, 18, 21),
    '4': extraer_sprite(1374, 2, 18, 21),
    '5': extraer_sprite(1394, 2, 18, 21),
    '6': extraer_sprite(1414, 2, 18, 21),
    '7': extraer_sprite(1434, 2, 18, 21),
    '8': extraer_sprite(1454, 2, 18, 21),
    '9': extraer_sprite(1474, 2, 18, 21),
}

game_over_sprite = extraer_sprite(1294, 29, 381, 21)

# Cargar los 8 frames del botón (0, 72, 144, 216, 288, 360, 432, 504)
boton_frames = [
    extraer_sprite(0, 130, 72, 64),
    extraer_sprite(72, 130, 72, 64),
    extraer_sprite(144, 130, 72, 64),
    extraer_sprite(216, 130, 72, 64),
    extraer_sprite(288, 130, 72, 64),
    extraer_sprite(360, 130, 72, 64),
    extraer_sprite(432, 130, 72, 64),
    extraer_sprite(504, 130, 72, 64),
]

class Dinosaurio(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.frame_left = dino_left
        self.frame_right = dino_right
        self.frame_standing = dino_standing
        self.frame_agachado_1 = dino_agachado_1
        self.frame_agachado_2 = dino_agachado_2
        self.image = self.frame_standing
        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = ALTO - 120
        self.velocidad_y = 0
        self.en_aire = False
        self.agachado = False
        self.contador_animacion = 0
        self.altura_original = ALTO - 120
        self.altura_agachado = ALTO - 80

    def saltar(self):
        if not self.en_aire and not self.agachado:
            self.velocidad_y = -15
            self.en_aire = True

    def agacharse(self):
        self.agachado = True
        if not self.en_aire:
            self.rect.y = self.altura_agachado
        self.velocidad_y = 0

    def levantarse(self):
        self.agachado = False
        if not self.en_aire:
            self.rect.y = self.altura_original
        self.velocidad_y = 0

    def update(self):
        if self.agachado and self.en_aire:
            self.velocidad_y += 1.2
        else:
            self.velocidad_y += 0.6
        
        self.rect.y += self.velocidad_y

        if self.rect.y >= self.altura_original:
            self.rect.y = self.altura_original
            self.velocidad_y = 0
            self.en_aire = False

        if self.agachado and not self.en_aire:
            self.rect.y = self.altura_agachado

        if self.agachado:
            self.contador_animacion += 1
            if self.contador_animacion % 10 < 5:
                self.image = self.frame_agachado_1
            else:
                self.image = self.frame_agachado_2
        elif not self.en_aire:
            self.contador_animacion += 1
            if self.contador_animacion % 10 < 5:
                self.image = self.frame_left
            else:
                self.image = self.frame_right
        else:
            self.image = self.frame_standing

class Obstaculo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = random.choice([cactus_1, cactus_3])
        self.rect = self.image.get_rect()
        self.rect.x = ANCHO
        self.rect.y = ALTO - 120
        self.velocidad = -7

    def update(self):
        self.rect.x += self.velocidad
        if self.rect.x < -50:
            self.kill()

class Pajaro(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.frame_1 = pajaro_1
        self.frame_2 = pajaro_2
        self.image = self.frame_1
        self.rect = self.image.get_rect()
        self.rect.x = ANCHO
        self.rect.y = ALTO - 180
        self.velocidad = -7
        self.contador_animacion = 0

    def update(self):
        self.rect.x += self.velocidad
        
        self.contador_animacion += 1
        if self.contador_animacion % 8 < 4:
            self.image = self.frame_1
        else:
            self.image = self.frame_2
        
        if self.rect.x < -100:
            self.kill()

class Nube(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = cloud
        self.rect = self.image.get_rect()
        self.rect.x = ANCHO
        self.rect.y = random.randint(30, 100)
        self.velocidad = -3

    def update(self):
        self.rect.x += self.velocidad
        if self.rect.x < -60:
            self.kill()

todos_sprites = pygame.sprite.Group()
obstaculos = pygame.sprite.Group()
nubes = pygame.sprite.Group()
pajaros = pygame.sprite.Group()

dinosaurio = Dinosaurio()
todos_sprites.add(dinosaurio)

puntuacion = 0
game_over = False
contador_obstaculos = 0
contador_nubes = 0
contador_boton = 0
animacion_boton_completa = False

ejecutando = True
while ejecutando:
    reloj.tick(FPS)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                if not game_over:
                    dinosaurio.saltar()
                else:
                    game_over = False
                    puntuacion = 0
                    contador_obstaculos = 0
                    contador_nubes = 0
                    contador_boton = 0
                    animacion_boton_completa = False
                    obstaculos.empty()
                    nubes.empty()
                    pajaros.empty()
            elif evento.key == pygame.K_DOWN:
                if not game_over:
                    dinosaurio.agacharse()
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_DOWN:
                dinosaurio.levantarse()

    if not game_over:
        todos_sprites.update()
        obstaculos.update()
        nubes.update()
        pajaros.update()

        contador_obstaculos += 1
        dificultad = max(50, 90 - (puntuacion // 500))
        if contador_obstaculos > dificultad:
            if random.random() < 0.7:
                obstaculo = Obstaculo()
                todos_sprites.add(obstaculo)
                obstaculos.add(obstaculo)
                if random.random() < 0.3:
                    obstaculo2 = Obstaculo()
                    obstaculo2.rect.x = ANCHO + 500
                    todos_sprites.add(obstaculo2)
                    obstaculos.add(obstaculo2)
            else:
                pajaro = Pajaro()
                todos_sprites.add(pajaro)
                pajaros.add(pajaro)
            contador_obstaculos = 0

        contador_nubes += 1
        if contador_nubes > 120:
            nube = Nube()
            todos_sprites.add(nube)
            nubes.add(nube)
            contador_nubes = 0

        colisiones = pygame.sprite.spritecollide(dinosaurio, obstaculos, False)
        colisiones_pajaros = pygame.sprite.spritecollide(dinosaurio, pajaros, False)
        if colisiones or colisiones_pajaros:
            game_over = True

        puntuacion += 3

    pantalla.fill(BLANCO)
    pantalla.blit(horizon, (0, ALTO - 35))

    todos_sprites.draw(pantalla)
    obstaculos.draw(pantalla)
    nubes.draw(pantalla)
    pajaros.draw(pantalla)

    puntos_str = str(int(puntuacion // 10)).zfill(8)
    x_offset = ANCHO - 200
    for digito in puntos_str:
        if digito in numeros:
            pantalla.blit(numeros[digito], (x_offset, 20))
            x_offset += 20

    if game_over:
        overlay = pygame.Surface((ANCHO, ALTO))
        overlay.set_alpha(100)
        overlay.fill(BLANCO)
        pantalla.blit(overlay, (0, 0))

        rect_gameover = game_over_sprite.get_rect(center=(ANCHO // 2, ALTO // 2 - 50))
        pantalla.blit(game_over_sprite, rect_gameover)

        texto_puntuacion_final = fuente.render(f"Puntuacion Final: {int(puntuacion // 10)}", True, NEGRO)
        
        rect_puntuacion = texto_puntuacion_final.get_rect(center=(ANCHO // 2, ALTO // 2))
        pantalla.blit(texto_puntuacion_final, rect_puntuacion)

        # Mostrar botón de reinicio animado (1 segundo en el primer frame, luego rápido)
        if not animacion_boton_completa:
            contador_boton += 1
            
            if contador_boton <= 60:  # Primer frame: 1 segundo
                frame_index = 0
            else:
                # Resto de frames: rápido (2 frames por frame de animación)
                frame_index = min(1 + ((contador_boton - 60) // 2), len(boton_frames) - 1)
                
                if frame_index >= len(boton_frames) - 1:
                    animacion_boton_completa = True
        else:
            frame_index = len(boton_frames) - 1
        
        rect_boton = boton_frames[frame_index].get_rect(center=(ANCHO // 2, ALTO // 2 + 60))
        pantalla.blit(boton_frames[frame_index], rect_boton)

    pygame.display.flip()

pygame.quit()
sys.exit()