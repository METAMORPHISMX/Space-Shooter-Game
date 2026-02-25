import pygame
import random

pygame.init()

# Screen
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Space Shooter")

# Colors
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)

# Player
player_width = 50
player_height = 60
player_x = width // 2
player_y = height - 80
player_speed = 5

# Enemy
enemy_width = 50
enemy_height = 50
enemy_x = random.randint(0, width - enemy_width)
enemy_y = 0
enemy_speed = 4

# Bullet
bullet_width = 5
bullet_height = 10
bullet_x = 0
bullet_y = 0
bullet_speed = 7
bullet_active = False

score = 0
font = pygame.font.SysFont(None, 35)
clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)
    screen.fill(black)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not bullet_active:
                bullet_x = player_x + player_width // 2
                bullet_y = player_y
                bullet_active = True

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed

    if keys[pygame.K_RIGHT] and player_x < width - player_width:
        player_x += player_speed

    # Bullet movement
    if bullet_active:
        bullet_y -= bullet_speed
        if bullet_y < 0:
            bullet_active = False

    # Enemy movement
    enemy_y += enemy_speed
    if enemy_y > height:
        enemy_y = 0
        enemy_x = random.randint(0, width - enemy_width)

    # Collision detection
    if (bullet_active and
        bullet_x > enemy_x and bullet_x < enemy_x + enemy_width and
        bullet_y > enemy_y and bullet_y < enemy_y + enemy_height):
        
        score += 1
        enemy_y = 0
        enemy_x = random.randint(0, width - enemy_width)
        bullet_active = False

    # Draw objects
    pygame.draw.rect(screen, white, (player_x, player_y, player_width, player_height))
    pygame.draw.rect(screen, red, (enemy_x, enemy_y, enemy_width, enemy_height))

    if bullet_active:
        pygame.draw.rect(screen, white, (bullet_x, bullet_y, bullet_width, bullet_height))

    score_text = font.render("Score: " + str(score), True, white)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
