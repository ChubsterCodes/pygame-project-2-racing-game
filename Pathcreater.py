import pygame,sys
from Utils import scale_image

TRACK = scale_image(pygame.image.load('Graphics/track.png'), 0.8)
TRACK_BORDER = scale_image(pygame.image.load('Graphics/track_border_mask3.png'), 0.8)
FINISH = pygame.image.load('Graphics/Finish_line.png')
FINISH_POSITION = (70, 400)
FPS = 60

WIDTH, HEIGHT = TRACK.get_width(), TRACK.get_height()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI PATHCREATER ")

clock = pygame.time.Clock()

points = []
while True:
    clock.tick(FPS)
    WIN.blit(TRACK, (0,0))
    WIN.blit(FINISH,FINISH_POSITION)
    WIN.blit(TRACK_BORDER, (0,0))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            point = pygame.mouse.get_pos()
            points.append(point)
            pygame.draw.circle(WIN, (255,0,0),point,10)
            pygame.display.update()
            
        if event.type == pygame.QUIT:
            pygame.quit()
            print(points)
            sys.exit()
            break
            