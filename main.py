import pygame

from constants import *
from player import Player
from asteroid import Asteroid  # Needed to set Asteroid.containers
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    # Assign container groups
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable,)
    Shot.containers = (updatable, drawable)

    # Create game objects
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)

    # Game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if player.shoot_timer <= 0:
                        direction = pygame.Vector2(0, 1).rotate(player.rotation)
                        velocity = direction * 300
                        Shot(player.position.x, player.position.y, velocity)
                        player.shoot_timer = PLAYER_SHOOT_COOLDOWN
                    # Create a shot in the direction the player is facing
                    direction = pygame.Vector2(0, 1).rotate(player.rotation)
                    velocity = direction * 300  # Adjust speed as needed
                    Shot(player.position.x, player.position.y, velocity)



        screen.fill((0, 0, 0))
        dt = clock.get_time() / 1000

        for sprite in updatable:
            sprite.update(dt)

    # Check for collisions between player and asteroids
        for asteroid in asteroids:
            if player.collisions(asteroid):
                print("Game over!")
                pygame.quit()
                sys.exit()

        # Check for collisions between bullets and asteroids
        for asteroid in asteroids:
            for sprite in updatable:
                if isinstance(sprite, Shot):
                    if sprite.collisions(asteroid):
                        sprite.kill()
                        asteroid.split()


        for s in drawable: 
            s.draw(screen)

        player.draw(screen)  # If player isn't in drawable group

        pygame.display.flip()
        clock.tick(60)

    # Update game objects
    player.update()
    asteroids.update()

    pygame.quit()

if __name__ == "__main__":
    main()
