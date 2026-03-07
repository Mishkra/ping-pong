from pygame import *

main_win = display.set_mode((700, 500))

clock = time.Clock()

game = True

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, width, height, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        main_win.blit(self.image, (self.rect.x, self.rect.y))
    
class Platforms(GameSprite):
    def updateL(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 395:
            self.rect.y += self.speed
    def updateR(self):
        keys = key.get_pressed()
        if keys[K_i] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_k] and self.rect.y < 395:
            self.rect.y += self.speed

class Ball(GameSprite):
    pass

platformL = Platforms('platformL.png', 10, 200, 30, 100, 5)
platformR = Platforms('platformR.png', 660, 200, 30, 100, 5)

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    main_win.fill((2, 229, 161))
    platformL.updateL()
    platformL.reset()
    platformR.updateR()
    platformR.reset()
    clock.tick(60)
    display.update()