import pygame
import random

pygame.init()

# Screen
width = 400
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (200, 0, 0)
green = (0, 200, 0)
gray = (50, 50, 50)

# Player car
player_width = 50
player_x = width // 2
player_y = height - 80
player_speed = 5

# Enemy car
enemy_width = 50
enemy_x = random.randint(0, width - enemy_width)
enemy_y = -100
enemy_speed = 5

score = 0
font = pygame.font.SysFont("Arial", 24)

def show_score():
    text = font.render("Score: " + str(score), True, white)
    screen.blit(text, (10, 10))

def draw_road():
    screen.fill(gray)
    pygame.draw.rect(screen, white, (50, 0, 5, height))
    pygame.draw.rect(screen, white, (width-55, 0, 5, height))

def game_loop():
    global player_x, enemy_x, enemy_y, score

    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player_x > 60:
            player_x -= player_speed

        if keys[pygame.K_RIGHT] and player_x < width - 110:
            player_x += player_speed

        enemy_y += enemy_speed

        if enemy_y > height:
            enemy_y = -100
            enemy_x = random.randint(60, width - 110)
            score += 1

        # Collision detection
        if (player_y < enemy_y + enemy_width and
            player_y + player_width > enemy_y and
            player_x < enemy_x + enemy_width and
            player_x + player_width > enemy_x):
            print("Game Over! Score:", score)
            running = False

        # Drawing
        draw_road()

        # Player car
        pygame.draw.rect(screen, green, (player_x, player_y, player_width, player_width))

        # Enemy car
        pygame.draw.rect(screen, red, (enemy_x, enemy_y, enemy_width, enemy_width))

        show_score()

        pygame.display.update()

    pygame.quit()

game_loop()