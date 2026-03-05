from pygame import *

main_win = display.set_mode((700, 500))
main_win.fill((2, 229, 161))

clock = time.Clock()

game = True

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
            
    clock.tick(60)
    display.update()