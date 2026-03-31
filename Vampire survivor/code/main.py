from settings import *
from spirits import *
from gun import *
from ball import Ball
from player import Player
from enemy import Enemy
from pygame import *
from random import randint, choice
from pytmx.util_pygame import load_pygame 
z


class Game:
    def __init__(self):
        #setup
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Survivor')
        self.clock = pygame.time.Clock()
        self.running = True
        
        

        self.enemy_event = pygame.event.custom_type()
        pygame.time.set_timer(self.enemy_event,300)
        self.spawn_positions=[]

        # groups
        self.enemies_sprites = pygame.sprite.Group()
        self.allsprites = AllSprites()
        self.collision_sprites  = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.setup()
        


    def setup(self):
        map = load_pygame(join("Vampire survivor","data","maps","world.tmx"))

        for x, y, image in map.get_layer_by_name("Ground").tiles():
            Sprite((x*TILE_SIZE, y*TILE_SIZE), image, self.allsprites)

        for obj in map.get_layer_by_name("Objects"):
            CollisionSprite((obj.x, obj.y), obj.image, (self.allsprites, self.collision_sprites))
            
        for collision in map.get_layer_by_name("Collisions"):
            CollisionSprite((collision.x,collision.y),pygame.Surface((collision.width,collision.height)),self.collision_sprites)


        for marker in map.get_layer_by_name("Entities"):
            if marker.name == 'Player':
                 self.player = Player((marker.x,marker.y), self.allsprites, self.collision_sprites)
                 self.gun = Gun(self.player,self.allsprites, self.bullet_sprites)
            if marker.name == 'Enemy':
                self.spawn_positions.append((marker.x, marker.y))

    def run(self):
        while self.running:
            #dt
            dt = self.clock.tick(180) / 1000 # convert in seconds

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == self.enemy_event:
                    Enemy(choice(self.spawn_positions), (self.allsprites, self.enemies_sprites),self.collision_sprites,self.player)
    

            self.display_surface.fill("green")

            #update
            self.allsprites.update(dt)
            # draw
            self.allsprites.draw((self.player.rect.center))
            pygame.display.update()
        pygame.quit()


class CollisionSprite(pygame.sprite.Sprite):

    def __init__(self, pos, surf, groups):
        
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(topleft=pos)


class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(topleft=pos)  
        self.ground = True 
        self.gun = True


if __name__ == '__main__':
    game = Game()
    game.run()