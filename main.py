#pgzero
import random
WIDTH = 600 # Ancho de la ventana
HEIGHT = 300 # Altura de la ventana
TITLE = "Corredor de Alienígenas" # Título para la ventana de juego
FPS = 30 #  Número de fotogramas por segundo
# Objetos
alien = Actor('Alien', (50, 240))
background = Actor("Background")
box = Actor('box', (550, 265))
new_image = 'Alien' #Seguimiento de la imagen actual
bee = Actor('bee', (850, 175))
go = Actor("GO")
game_over = 0
count = 0
speed = 5
jumping = 0

def draw():
    background.draw()
    alien.draw()
    box.draw()
    bee.draw()
    screen.draw.text('Score: ' + str(count), pos=(10, 10), color="white", fontsize = 24)
    if game_over == 1:
        go.draw()
        screen.draw.text('Press Enter', pos=(170, 150), color= "white", fontsize = 36)
        screen.draw.text('Final Score: ' + str(count), pos=(160, 200), color= "yellow", fontsize = 24)
        
def update(dt):
    global new_image
    global game_over
    global count
    global speed
    global jumping
    
    # Movimiento de la abeja
    if bee.x > -20:
        bee.x = bee.x - speed
    else:
        bee.x = WIDTH + random.randint(50, 200)
        bee.y = random.randint(150, 250)
        count = count + 1
        
    # Movimiento de la caja
    if box.x > -20:
        box.x = box.x - speed
        box.angle = box.angle + 5
    else:
        box.x = WIDTH + random.randint(100, 300)
        count = count + 1
        
    # Velocidad aumenta cada 5 puntos
    if count > 0 and count % 5 == 0:
        speed = 5 + count // 5
        
    # Controles
    if keyboard.left or (keyboard.a and alien.x > 20):
        alien.x = alien.x - 5
        if new_image != 'left':
            alien.image = 'left'
            new_image = 'left'
    elif keyboard.right or (keyboard.d and alien.x < 580):
        alien.x = alien.x + 5
        if new_image != 'right':
            alien.image = 'right'
            new_image = 'right'
    elif keyboard.down or keyboard.s:
        if new_image != 'duck':
            alien.image = 'duck'
            new_image = 'duck'
            alien.y = 250
    else:
        if alien.y > 240 and new_image == 'duck':
            alien.image = 'Alien'
            new_image = 'Alien'
            alien.y = 240
    
    if game_over == 1 and keyboard.enter:
        game_over = 0 
        count = 0
        speed = 5
        jumping = 0
        alien.pos = (50, 240)
        alien.image = 'Alien'
        new_image = 'Alien'
        box.pos = (550, 265)
        box.angle = 0
        bee.pos = (850, 175)
    
    # Colisión
    if alien.colliderect(box) or alien.colliderect(bee):
        game_over = 1
        
def on_key_down(key):
    global jumping
    # Salto
    if keyboard.space or keyboard.up or keyboard.w:
        if alien.y >= 240 and jumping == 0:
            jumping = 1
            alien.y = 100
            animate(alien, tween='bounce_end', duration=2.5, y=240, on_finished=aterrizar)

def aterrizar():
    global jumping
    jumping = 0
