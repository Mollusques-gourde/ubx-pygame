import pygame

# Initialize Pygame
pygame.init()

# Set window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Create the display surface (the game window)
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

pygame.display.set_caption("test 1")

# Game loop control
running = True

#set surface
surf = pygame.Surface((100, 200))
x=50

# Main game loop
while running:
	# Handle events (e.g. quitting)
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
			
    display_surface.fill('darkgray')
    display_surface.blit(surf,(x,150))
	x=x+0.1
	surf.fill("orange")

	# Update the display
    pygame.display.update()


# Quit Pygame properlyA

pygame.quit()