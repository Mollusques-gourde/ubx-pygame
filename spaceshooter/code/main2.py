import pygame

from os.path import join
from random import randint


pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Space shooter')
running = True

# surface
surf = pygame.Surface((100,200))
x=100
star_surface = pygame.image.load(join("spaceshooter","images", "star.png")).convert_alpha()
path=join("spaceshooter","images","player.png")
player_surface = pygame.image.load(path).convert_alpha()
center_x = WINDOW_WIDTH /2
center_y = WINDOW_HEIGHT /2
player_rect = player_surface.get_frect(center=(center_x, center_y))

star_positions = []
for i in range(20):
	star_positions.append((randint(0, WINDOW_WIDTH), randint(0, WINDOW_HEIGHT)))

# Meteor centered
meteor_surface = pygame.image.load(join("spaceshooter","images","meteor.png")).convert_alpha()
meteor_rect = meteor_surface.get_frect(center=(WINDOW_WIDTH/2, WINDOW_HEIGHT/2))

# Laser in bottom-left with 20px padding
laser_surface = pygame.image.load(join("spaceshooter","images","laser.png")).convert_alpha()
laser_rect = laser_surface.get_frect(bottomleft=(20, WINDOW_HEIGHT - 20))

clock = pygame.time.Clock()
player_speed = 300
player_direction = pygame.math.Vector2(0, 0)

while running:
    dt = clock.tick(60) / 1000 # convert in seconds
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        

    keys = pygame.key.get_pressed()
    player_direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
    player_direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
    keys_just_pressed = pygame.key.get_just_pressed()
    if keys_just_pressed[pygame.K_SPACE] :
             print('fire laser')
    
    if player_direction.x > 0 or player_direction.y > 0:
        player_direction = player_direction.normalize()

    player_rect.center = player_rect.center + player_direction * player_speed * dt 

    display_surface.fill('darkgray')
    for pos in star_positions:
        display_surface.blit(star_surface, pos)

    display_surface.blit(meteor_surface,meteor_rect)
    display_surface.blit(player_surface,player_rect)
    display_surface.blit(laser_surface,laser_rect)
    
    pygame.display.update()
pygame.quit()