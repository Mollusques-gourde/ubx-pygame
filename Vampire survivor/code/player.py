from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, collision_sprites):
        super().__init__(groups)
        self.load_images()
        self.frame_index=0
        self.state = 'down'
        self.image = pygame.image.load(join("Vampire survivor", "images", "player", "down", "0.png")).convert_alpha()

        self.rect = self.image.get_frect(center=pos)
        self.collision_sprites = collision_sprites

        self.direction = pygame.math.Vector2(0,0)
        self.speed = 500  

        self.hitbox_rect = self.rect.inflate(-75, -90)

    def key(e):
        return int(e.split(".")[0])
    
    def load_images(self):
        self.frames={'left':[],'right':[],'down':[],'up':[]}
        for state in self.frames.keys():            
            for folder_path,subfolders, file_names in walk(join("Vampire survivor","images","player", state)):                
                if file_names:
                    for file_name in sorted(file_names,key=Player.key):
                        full_path = join(folder_path,file_name)
                        surf=pygame.image.load(full_path).convert_alpha()
                        self.frames[state].append(surf)

    def animate(self, dt):

        if self.direction.x != 0:
            if self.direction.x >0:
                self.state = 'right'
            else:
                self.state = 'left'
        if self.direction.y != 0:
            if self.direction.y >0:
                self.state = 'down'
            else:
                self.state = 'up'
        if self.direction.x == 0 and self.direction.y == 0:
            self.frame_index = 0
            images = self.frames[self.state]
            self.image = images[int(self.frame_index) % len(images)]
            return
           

        self.frame_index = self.frame_index + 15 *dt        
        images = self.frames[self.state]
        self.image = images[int(self.frame_index) % len(images)]

    def move(self, dt):
        self.hitbox_rect.x = self.hitbox_rect.x + self.direction.x * self.speed * dt 
        self.collision('horizontal')
        self.hitbox_rect.y = self.hitbox_rect.y + self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox_rect.center 

    def input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        self.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
        if self.direction.x > 0 or self.direction.y > 0:
            self.direction = self.direction.normalize()

    def collision(self, direction):
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction=='horizontal':
                    if self.direction.x >0:
                        self.hitbox_rect.right=sprite.rect.left
                    if self.direction.x <0:
                        self.hitbox_rect.left=sprite.rect.right
                    
                if direction=='vertical':
                    if self.direction.y >0:
                        self.hitbox_rect.bottom=sprite.rect.top
                    if self.direction.y <0:
                        self.hitbox_rect.top=sprite.rect.bottom


    
    def update(self, dt):
        self.input()
        self.move(dt)
        self.animate(dt)
