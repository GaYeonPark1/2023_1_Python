import pygame

pygame.init()
screen=pygame.display.set_mode([200,100])

CNT=0
BLUE=(0,0,225)
WHITE=(255,255,255)
font=pygame.font.SysFont('Arial',20)
clock=pygame.time.Clock()

done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done =True

    screen.fill(WHITE)
    text=font.render(str(CNT), True, BLUE)
    screen.blit(text, [90, 40])
    CNT +=1
    pygame.display.update()
    clock.tick(1)
