from settings import *

class AllSprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.offset = pygame.Vector2(0,0)

    
    def key(e):        
        return e.rect.centery


    def draw(self, posplayer):

        self.offset.x = -(posplayer[0] - WINDOW_WIDTH/2)
        self.offset.y = -(posplayer[1] - WINDOW_HEIGHT/2)


        

        ground_sprites = []        
        object_sprites = []
        bullet = []
        gun=[]
        for sprite in self:
            if hasattr(sprite,'ground'):
                ground_sprites.append(sprite)

            else:
                object_sprites.append(sprite)

        for sprite in ground_sprites:
            self.display_surface.blit(sprite.image, sprite.rect.topleft + self.offset)

        sortedsprites = sorted(object_sprites, key= AllSprites.key)   

        for sprite in sortedsprites:
            self.display_surface.blit(sprite.image, sprite.rect.topleft + self.offset)
            
        