import pygame
import sys

WIDTH, HEIGHT = 800, 600
FPS = 60

# Jugador
player_pos = [400-25, 300-25]
player_speed = 5
player_size = 50

# Enemigo
enemy_pos = [200, 150]
enemy_size = 50
enemy_speed = [3, 3]

# Puntaje
score = 0
font = None
collision_cooldown = 0

# Sonido de colisión
collision_sound = None
rebote_sound = None

def init_game():
    pygame.mixer.init()
    global collision_sound
    collision_sound = pygame.mixer.Sound("golpe.wav")
    global rebote_sound
    rebote_sound = pygame.mixer.Sound("rebote.wav")
    
    global font

    pygame.init()
    
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mi juego 2D")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 36)

    return screen, clock

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True

def update():
    global score, collision_cooldown

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += player_speed

    # límites
    if player_pos[0] < 0:
        player_pos[0] = 0
    if player_pos[0] > WIDTH - player_size:
        player_pos[0] = WIDTH - player_size
    if player_pos[1] < 0:
        player_pos[1] = 0
    if player_pos[1] > HEIGHT - player_size:
        player_pos[1] = HEIGHT - player_size

    # movimiento enemigo
    # difficulty scaling (dificultad progresiva)
    speed_multiplier = 1 + (score * 0.1)

    enemy_pos[0] += enemy_speed[0] * speed_multiplier
    enemy_pos[1] += enemy_speed[1] * speed_multiplier

    # rebote enemigo
    if enemy_pos[0] < 0 or enemy_pos[0] > WIDTH - enemy_size:
        enemy_speed[0] *= -1
        rebote_sound.play()
    if enemy_pos[1] < 0 or enemy_pos[1] > HEIGHT - enemy_size:
        enemy_speed[1] *= -1
        rebote_sound.play()

    # cooldown
    if collision_cooldown > 0:
        collision_cooldown -= 1

    if check_collision() and collision_cooldown == 0:
        score += 1
        collision_sound.play()
        collision_cooldown = 30

def check_collision():
    player_rect = pygame.Rect(*player_pos, player_size, player_size)
    enemy_rect = pygame.Rect(*enemy_pos, enemy_size, enemy_size)
    return player_rect.colliderect(enemy_rect)

def draw(screen):
    screen.fill((0, 0, 0))

    collision = check_collision()

    if collision:
        player_color = (255, 255, 0)
    else:
        player_color = (0, 255, 0)

    pygame.draw.rect(screen, player_color, (*player_pos, player_size, player_size))
    pygame.draw.rect(screen, (255, 0, 0), (*enemy_pos, enemy_size, enemy_size))

    # mostrar score
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

def main():
    screen, clock = init_game()
    running = True

    while running:
        running = handle_events()
        update()

        draw(screen)
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()