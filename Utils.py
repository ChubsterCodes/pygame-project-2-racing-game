import pygame






def scale_image(img, factor):
    size = round(img.get_width() * factor), round(img.get_height() * factor)
    return pygame.transform.scale(img, size)

def blit_rotate_center(win, image, topleft, angle):
    rotated_image = pygame.transform.rotate(image, angle)
    new_rect = rotated_image.get_rect(center=image.get_rect(topleft=topleft).center)

    win.blit(rotated_image, new_rect.topleft)
    
def blit_text_center(win,font,text):
    text_render = font.render(text, 1, (200, 200, 200))
    win.blit(text_render, (win.get_width()/2 - text_render.get_width()/2, win.get_height()/2 - text_render.get_height()/2))


