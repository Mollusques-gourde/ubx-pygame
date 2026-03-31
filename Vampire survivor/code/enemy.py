
from settings import *

from random import randint, choice

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups, collision_sprites, player):
        super().__init__(groups)
        self.load_images()
        self.target = player
        self.state = choice(['bat','blob','skeleton'])
        self.frame_index = 0
        self.image = pygame.image.load(join("Vampire survivor", "images", "enemies","bat", "0.png")).convert_alpha()
        self.rect = self.image.get_frect(center=pos)   
        self.direction = pygame.Vector2(0,0)
        self.speed = 500   
        self.collision_sprites = collision_sprites
        self.hitbox_rect = self.rect.inflate(-60,-90)        
            

    def key(e):
        return int(e.split(".")[0])
    
    def load_images(self):
        self.frames={'bat':[],'blob':[],'skeleton':[]}
        for state in self.frames.keys():            
            for folder_path,subfolders, file_names in walk(join("Vampire survivor","images","enemies", state)):                
                if file_names:
                    for file_name in sorted(file_names,key=Enemy.key):
                        full_path = join(folder_path,file_name)
                        surf=pygame.image.load(full_path).convert_alpha()
                        self.frames[state].append(surf)
    
    
    def move(self, dt):
        player_pos = pygame.Vector2(self.target.rect.center)
        enemy_pos = pygame.Vector2(self.rect.center)
        self.direction = player_pos - enemy_pos
        if self.direction:
            self.direction=self.direction.normalize()
        self.hitbox_rect.x = self.hitbox_rect.x + self.direction.x * self.speed * dt 
        self.collision('horizontal')
        self.hitbox_rect.y = self.hitbox_rect.y + self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox_rect.center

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

    def animate(self, dt):        
        self.frame_index = self.frame_index + 5 *dt        
        images = self.frames[self.state]
        self.image = images[int(self.frame_index) % len(images)]

    def update(self, dt):
        self.move(dt)
        self.animate(dt)