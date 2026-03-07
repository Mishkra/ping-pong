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

# class Ball(GameSprite):
#     def update(self, speed_x, speed_y):
#         self.rect.x += speed_x
#         self.rect.y += speed_y
#         if self.rect.y > 450 or self.rect.y < 0:
#             speed_y *= -1
#         if sprite.collide_rect(self, platformL) or sprite.collide_rect(self, platformR):
#             speed_x *= -1.1

platformL = Platforms('platformL.png', 10, 200, 30, 100, 5)
platformR = Platforms('platformR.png', 660, 200, 30, 100, 5)
ball = GameSprite('ball.png', 325, 225, 50, 50, 5)
font.init()
win1 = font.SysFont('Arial', 60).render('Left player wins', True, (0, 255, 0))
win2 = font.SysFont('Arial', 60).render('Right player wins', True, (0, 255, 0))
speed_x = 3
speed_y = 3
finish = False
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        main_win.fill((2, 229, 161))
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        if ball.rect.y > 450 or ball.rect.y < 0:
            speed_y *= -1
        if sprite.collide_rect(ball, platformL) or sprite.collide_rect(ball, platformR):
            speed_x *= -1.08
        if ball.rect.x > 650:
            main_win.blit(win1, (200, 180))
            finish = True
        if ball.rect.x < 0:
            main_win.blit(win2, (200, 280))
            finish = True
        ball.reset()
        platformL.updateL()
        platformL.reset()
        platformR.updateR()
        platformR.reset()
    clock.tick(60)
    display.update()