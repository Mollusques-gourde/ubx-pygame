import pygame
from os.path import join
from random import randint

# Initialize Pygame
pygame.init()


# Set window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Create the display surface (the game window)
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

pygame.display.set_caption("spaceshooter") #nom de la fenetre

#Gestion Frame
clock = pygame.time.Clock()


#Path to images
pathmeteor= join("spaceshooter","images","meteor.png")

explosion_frames = []
for i in range(21):
    path=join("spaceshooter","images","explosion",f"{i}.png")
    explosion_frames.append(pygame.image.load(path).convert_alpha())

font = pygame.font.Font(join("spaceshooter","images","Oxanium-Bold.ttf"),40)

#Class

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        path=join("spaceshooter","images","player.png")
        self.image = pygame.image.load(path).convert_alpha()


        center_x = WINDOW_WIDTH /2
        center_y = WINDOW_HEIGHT /2
        self.rect = self.image.get_frect(center=(center_x, center_y))

        self.player_speed = 500
        self.player_direction = pygame.math.Vector2(1, 1)


        pathlaser= join("spaceshooter","images","laser.png")
        self.lasersurf = pygame.image.load(pathlaser).convert_alpha()


        self.can_shoot = True
        self.laser_shoot_time = 0
        self.cooldown_duration = 500
    
    def laser_timer(self):
        if not self.can_shoot:
            current_time= pygame.time.get_ticks()
            if current_time - self.laser_shoot_time >=self.cooldown_duration:
                self.can_shoot=True

    def update(self, dt):  
        #print("Ship is being updated")

        #on récupère les touches pressées
        keys_instant = pygame.key.get_just_pressed()
        keys = pygame.key.get_pressed()

        #movement
    
        self.player_direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        self.player_direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
        if self.player_direction.x != 0 and self.player_direction.y != 0:
            self.player_direction = self.player_direction.normalize()
        if (self.rect.right >= WINDOW_WIDTH and self.player_direction.x > 0) or (self.rect.left <= 0 and self.player_direction.x < 0):
            self.player_direction[0] = 0
        if (self.rect.bottom >= WINDOW_HEIGHT and self.player_direction.y >= 0) or (self.rect.top <= 0 and self.player_direction.y < 0):
            self.player_direction[1] = 0

        self.rect.center = self.rect.center + self.player_direction * self.player_speed * dt 


        #shooting
        
        if keys[pygame.K_SPACE] and self.can_shoot :
            Laser(surface=self.lasersurf, pos=self.rect.midtop, groups=( all_sprites, laser_sprites))
            self.can_shoot = False
            self.laser_shoot_time = pygame.time.get_ticks()
        self.laser_timer()

class Stars(pygame.sprite.Sprite):
    def __init__(self, Groups):
        super().__init__(Groups)
        self.image = star_surf
        self.rect = self.image.get_frect(center=(randint(0,WINDOW_WIDTH),randint(0,WINDOW_HEIGHT)))

player=Player()

class Laser(pygame.sprite.Sprite):
    def __init__(self, surface, pos, groups):
        super().__init__(groups)
        self.image = surface
        self.rect = self.image.get_rect(midbottom=pos)

    
    def update(self, dt):
        self.rect.y -= 1500 * dt
        if self.rect.bottom < 0:
            self.kill()

class Meteor(pygame.sprite.Sprite):
    def __init__(self, surface, groups, WINDOW_WIDTH=WINDOW_WIDTH):
        super().__init__(groups)
        self.original_surface = surface
        self.rotation = randint(0,360)
        self.scale= randint(50,150)/100
        self.image = pygame.transform.rotozoom(self.original_surface, self.rotation, self.scale)


        self.rect = self.image.get_rect(midbottom=(randint(0,WINDOW_WIDTH), 0) )

        self.rock_direction = pygame.math.Vector2(randint(-50,50), randint(70,100))
        self.rock_speed = randint(7, 15)
        self.w = randint(-100, 100) 

    def update(self, dt, WINDOW_WIDTH=WINDOW_WIDTH, WINDOW_HEIGHT=WINDOW_HEIGHT):

        self.rotation += self.w * dt
        self.image= pygame.transform.rotozoom(self.original_surface, self.rotation, scale=self.scale)

        self.rect.center = self.rect.center + self.rock_direction * self.rock_speed * dt 
        if self.rect.top >= WINDOW_HEIGHT or self.rect.left >= WINDOW_WIDTH or self.rect.right <= 0:
            self.kill()
        

class AnimatedExplosion(pygame.sprite.Sprite):
    def __init__(self, groups, frames, pos, ):
        super().__init__(groups)

        self.scale= randint(50,150)/100
        self.rotation = randint(0,360)
        self.w = randint(-200, 200) 

        self.frames=frames
        self.frame_index=0
        self.original_image = self.frames[self.frame_index]
        self.image=pygame.transform.rotozoom(self.original_image, self.rotation, self.scale)

        self.rect = self.image.get_frect(center=pos)

    def update(self,dt):
        self.rotation += self.w * dt
        self.frame_index = self.frame_index + 50*dt
        if self.frame_index < len(self.frames) : 
            self.original_image = self.frames[int(self.frame_index)]
            self.image=pygame.transform.rotozoom(self.original_image, self.rotation, self.scale)
        else:
            self.kill()


#add all sprites to a group
all_sprites = pygame.sprite.Group()
meteor_sprites = pygame.sprite.Group()
laser_sprites = pygame.sprite.Group()

pathstar=join("spaceshooter","images","star.png")
star_surf=pygame.image.load(pathstar).convert_alpha()
for x in range(randint(0,70)):  
    Stars(all_sprites)

all_sprites.add(player)



# Game loop control
running = True
looser= False



def collisions():
    global running, looser
    for l in laser_sprites:
        collision_sprites = pygame.sprite.spritecollide(l, meteor_sprites, True, pygame.sprite.collide_mask)
        if collision_sprites:
            AnimatedExplosion(all_sprites, explosion_frames, l.rect.midtop)
            l.kill()
    collision_sprites = pygame.sprite.spritecollide(player, meteor_sprites, True, pygame.sprite.collide_mask)
    if collision_sprites:
        looser= True
        running=False


def display_score():
    current_time = pygame.time.get_ticks() // 100
    text_surface = font.render(str(current_time),True,(200,180,200), (155,135,155))
    text_rect = text_surface.get_frect(midbottom=(WINDOW_WIDTH/2, WINDOW_HEIGHT - 50))
    pygame.draw.rect(display_surface, (180,160,180), text_rect.inflate(20,10).move(0,-1), 50, 20, )    
    display_surface.blit(text_surface,text_rect)



meteor_surface= pygame.image.load(pathmeteor).convert_alpha()



meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 500)  # Triggers every 0.5 seconds

# Main game loop
while running:
    dt = clock.tick(120)/1000

    display_surface.fill('darkgray')

    # Handle events (e.g. quitting)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == meteor_event:
            Meteor(surface=meteor_surface, groups=(all_sprites, meteor_sprites))
    

    
    #update and draw all sprites

    all_sprites.update(dt)

    collisions()
    display_score()
    all_sprites.draw(display_surface)
	# Update the display
    pygame.display.update()




pathloser= join("spaceshooter","images","loser-red-stamp-on-a-transparent-background-free-png.png")
loser= pygame.image.load(pathloser).convert_alpha()
while looser:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            looser = False
    display_surface.blit(loser, (WINDOW_WIDTH/2 - loser.get_width()/2, WINDOW_HEIGHT/2 - loser.get_height()/2))
    pygame.display.update()


# Quit Pygame properl
pygame.quit()