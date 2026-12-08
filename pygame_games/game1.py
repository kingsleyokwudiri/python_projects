import pygame


def main():
    # Initialize pygame
    pygame.init()

    # Create the game window
    screen = pygame.display.set_mode((600, 400))
    pygame.display.set_caption("My First 2D Game")

    # Player settings
    player_x = 300
    player_y = 200
    player_speed = 5
    player_size = 40

    # Obstacle settings
    obstacle_size = 60
    obstacle_x = 150
    obstacle_y = 150

    # Add FPS control
    clock = pygame.time.Clock()

    # Game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Get keys being pressed
        keys = pygame.key.get_pressed()

        # Move the player
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        if keys[pygame.K_UP]:
            player_y -= player_speed
        if keys[pygame.K_DOWN]:
            player_y += player_speed

        # --- Boundaries (prevents leaving the screen) ---
        if player_x < 0:
            player_x = 0
        if player_x + player_size > 600:
            player_x = 600 - player_size

        if player_y < 0:
            player_y = 0
        if player_y + player_size > 400:
            player_y = 400 - player_size

        # --- Collision detection ---
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        obstacle_rect = pygame.Rect(obstacle_x, obstacle_y, obstacle_size, obstacle_size)
        if player_rect.colliderect(obstacle_rect):
            print("Collision detected!")
            # Reset player position
            player_x = 300
            player_y = 200

        # Draw background
        screen.fill((0, 0, 0))

        # Draw obstacle
        pygame.draw.rect(screen, (255, 0, 0), (obstacle_x, obstacle_y, obstacle_size, obstacle_size))

        # Draw the player
        pygame.draw.rect(screen, (255, 255, 255), (player_x, player_y, player_size, player_size))

        # Update the screen
        pygame.display.update()

        # Control game speed
        clock.tick(60)

    # Quit pygame
    pygame.quit()


if __name__ == "__main__":
    main()
