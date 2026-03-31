from settings import *
from  ball import Ball

class Gun(pygame.sprite.Sprite):
    def __init__(self, player, groups, bullet_sprites):
        super().__init__(groups)

        

        self.player = player
        self.mouse_pos = pygame.mouse.get_pos()

        self.distance = 200
        self.player_direction = pygame.Vector2(1,0)

        self.gun_surf = pygame.image.load(join("Vampire survivor", "images", "gun", "gun.png")).convert_alpha()
        self.image = pygame.transform.rotozoom(self.gun_surf, 0, 1)
        self.rect = self.image.get_frect(center=self.player.rect.center+self.player_direction*self.distance)  

        self.ball_surf = pygame.image.load(join("Vampire survivor", "images", "gun", "bullet.png")).convert_alpha()
        self.can_shoot=True  

        self.bullet_shoot_time = 0
        self.cooldown_duration = 100

        self.bullet_groups = (groups, bullet_sprites)



    def angle(self):

        
        if self.player_direction.x < 0:
            self.image = pygame.transform.rotozoom(self.gun_surf, -self.player_direction.angle_to(pygame.Vector2(1,0)), 1)
            self.image = pygame.transform.flip(self.image, False, True)
        else :
            self.image = pygame.transform.rotozoom(self.gun_surf, self.player_direction.angle_to(pygame.Vector2(1,0)), 1)

    def get_direction(self):
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        player_pos = pygame.Vector2((WINDOW_WIDTH/2, WINDOW_HEIGHT/2))
        self.player_direction = mouse_pos - player_pos
        self.player_direction=self.player_direction.normalize()

    def bullet_timer(self):
        if not self.can_shoot:
            current_time= pygame.time.get_ticks()
            if current_time - self.bullet_shoot_time >=self.cooldown_duration:
                self.can_shoot=True    
        
    def shoot(self):
        if pygame.mouse.get_pressed()[0] and self.can_shoot :
            if self.player_direction.x < 0:
                self.image_ball = pygame.transform.rotozoom(self.ball_surf, -self.player_direction.angle_to(pygame.Vector2(1,0)), 1)
                self.image_ball = pygame.transform.flip(self.image_ball, False, True)
            else :
                self.image_ball = pygame.transform.rotozoom(self.ball_surf, self.player_direction.angle_to(pygame.Vector2(1,0)), 1)
            Ball(groups=self.bullet_groups, surf=self.image_ball, pos=self.rect.center+self.player_direction*100, direction=self.player_direction)
            self.can_shoot = False
            self.bullet_shoot_time = pygame.time.get_ticks()
        self.bullet_timer()


    def update(self, dt):
        self.get_direction()
        self.angle()
        if self.player_direction.magnitude() != 0:
            self.player_direction = self.player_direction.normalize()
        self.rect.center = self.player.rect.center + self.player_direction * self.distance
        self.shoot()
