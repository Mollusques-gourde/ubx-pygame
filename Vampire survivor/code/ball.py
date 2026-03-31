from settings import *


class Ball(pygame.sprite.Sprite):
    def __init__(self, groups, surf, pos, direction):
        super().__init__(groups)
        self.image = surf
        self.direction = direction
        self.speed = 500
        self.rect = self.image.get_frect(center=pos)
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = 1000

    def update(self,dt):
        self.rect.center = self.rect.center + self.direction*self.speed*dt
        if pygame.time.get_ticks() - self.spawn_time > self.lifetime:
            self.kill()