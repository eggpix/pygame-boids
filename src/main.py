from boid import *
import pygame
import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Boids 2026")
clock = pygame.time.Clock()
running = True

# boid setup
BOID_AMOUNT = 500
START_VELOCITY = 1.5

boids = []
for b in range(BOID_AMOUNT):
    position = [random.uniform(0, screen.get_width()-1), random.uniform(0, screen.get_height()-1)]
    velocity = [random.uniform(-START_VELOCITY, START_VELOCITY), random.uniform(-START_VELOCITY, START_VELOCITY)]
    boids.append(Boid(position, velocity, screen.get_size()))

color_palette = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_i:
            color_palette = 1 if color_palette == 0 else 0
    screen.fill("#FFFFFF" if color_palette == 0 else "#101010")

    grid.clear()
    for boid in boids:
        boid.move()
        cell = (int(boid.position[0] // CELL_SIZE),
                int(boid.position[1] // CELL_SIZE))
        grid.setdefault(cell, []).append(boid)
        boid.draw(screen, color_palette)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
