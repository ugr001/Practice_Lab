import pygame
import random

pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Coin settings
coin_list = []
COIN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COIN_EVENT, 1500)

# Player score
score = 0

# Enemy speed
enemy_speed = 5
LEVEL_UP_SCORE = 10  # Increase speed every 10 coins

class Coin:
    def __init__(self):
        self.x = random.randint(50, WIDTH - 50)
        self.y = -20

        # Random weight (value)
        self.weight = random.choice([1, 2, 5])

    def move(self):
        self.y += 5

    def draw(self):
        color = (255, 215, 0)  # Gold
        pygame.draw.circle(screen, color, (self.x, self.y), 10)

# Game loop
running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Spawn new coins randomly
        if event.type == COIN_EVENT:
            coin_list.append(Coin())

    # Move and draw coins
    for coin in coin_list[:]:
        coin.move()
        coin.draw()

        # Collision check (simplified)
        if coin.y > HEIGHT:
            coin_list.remove(coin)

        # Example collision with player (replace with real check)
        if abs(coin.x - 200) < 20 and abs(coin.y - 500) < 20:
            score += coin.weight  # Add weighted score
            coin_list.remove(coin)

            # Increase enemy speed
            if score % LEVEL_UP_SCORE == 0:
                enemy_speed += 1

    pygame.display.update()