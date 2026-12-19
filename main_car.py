import pygame,math,random,sys,time
from Utils import scale_image ,blit_rotate_center,blit_text_center

pygame.font.init()
MAIN_FONT = pygame.font.SysFont("comicsans", 32)

GRASS = scale_image(pygame.image.load('Graphics/grass_tile.jpg'), 2.5)
TRACK = scale_image(pygame.image.load('Graphics/track.png'), 0.8)
TRACK_BORDER = scale_image(pygame.image.load('Graphics/track_border_mask5.png'), 0.8)
TRACK_BORDER_MASK = pygame.mask.from_surface(TRACK_BORDER)
WEAPON_CRATE = scale_image(pygame.image.load('Graphics/weapon_crate.png'),0.25)
#RED CAR IS THE PLAYER AND PURPLE CAR IS THE ENEMY 
RED_CAR = scale_image(pygame.image.load('Graphics/Purple_enemy_car2.png'), 0.55)
PURPLE_CAR = scale_image(pygame.image.load('Graphics/madmax_car.png'), 0.55)
PURPLE_CAR_MASK = pygame.mask.from_surface(PURPLE_CAR)
RED_CAR_MASK = pygame.mask.from_surface(RED_CAR)

BOOST = scale_image(pygame.image.load('Graphics/Nitro_boost.png'),0.45)

ENEMY_CAR = scale_image(pygame.image.load('Graphics/madmax_car.png'),0.55)


EXHAUST_FRAMES = [
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.4),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.45),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.5),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.45),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.4),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.45),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.5),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.45),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.4),
    scale_image(pygame.image.load('Graphics/exhaust_large_3.png'), 0.45)
]




FINISH = pygame.image.load('Graphics/Finish_line.png')
FINISH_MASK = pygame.mask.from_surface(FINISH)
FINISH_POSITION = (70, 400)

WIDTH, HEIGHT = TRACK.get_width(), TRACK.get_height()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game!")


FPS = 60
PATH_5 = [(124, 275), (123, 140), (154, 113), (196, 137), (198, 337), (244, 498), (300, 528), (389, 437), (387, 283), (396, 198), (805, 189), (874, 232), (866, 333), (765, 394), (573, 393), (531, 460), (585, 531), (767, 563), (845, 579), (861, 677), (856, 874), (792, 902), (720, 855), (673, 735), (622, 694), (567, 718), (510, 842), (452, 881), (331, 807), (131, 621), (129, 490), (130, 406)]
PATH_4 = [(76, 273), (80, 136), (147, 69), (221, 95), (239, 215), (239, 379), (254, 500), (325, 538), (369, 452), (364, 344), (366, 229), (414, 172), (802, 165), (891, 202), (904, 293), (855, 370), (721, 379), (588, 383), (530, 408), (519, 510), (665, 547), (847, 559), (886, 650), (891, 765), (881, 892), (790, 915), (695, 853), (693, 728), (621, 681), (536, 739), (530, 852), (467, 911), (381, 877), (125, 638), (112, 550), (111, 405)]
PATH_3 = [(104, 286), (106, 135), (156, 101), (220, 128), (218, 460), (254, 533), (336, 533), (372, 429), (375, 295), (380, 198), (440, 172), (781, 175), (883, 202), (900, 288), (852, 370), (654, 374), (549, 391), (519, 459), (576, 548), (791, 547), (874, 578), (879, 870), (806, 915), (710, 875), (696, 732), (615, 680), (537, 738), (528, 876), (445, 909), (144, 651), (106, 565), (107, 410), (974, 0)]
PATH_2 = [(81, 286), (77, 153), (149, 78), (226, 127), (231, 326), (242, 540), (326, 559), (391, 463), (385, 304), (386, 304), (407, 165), (702, 161), (870, 171), (915, 269), (881, 365), (726, 383), (541, 385), (505, 458), (580, 551), (793, 554), (899, 588), (908, 852), (834, 926), (717, 909), (685, 710), (611, 674), (535, 735), (523, 884), (411, 904), (136, 638), (110, 530), (107, 406)]
PATH = [
    (109.12, 364.32),
    (114.84, 297.44),
    (120.56, 230.56),
    (126.28, 163.68),
    (132.0, 96.8),
    (145.2, 120.56),
    (158.4, 144.32),
    (171.6, 168.08),
    (184.8, 191.84),
    (188.1, 212.96),
    (191.4, 234.08),
    (194.7, 255.2),
    (198.0, 276.32),
    (203.06, 300.3),
    (208.12, 324.28),
    (213.18, 348.26),
    (218.24, 372.24),
    (219.78, 397.76),
    (221.32, 423.28),
    (222.86, 448.8),
    (224.4, 474.32),
    (241.12, 488.18),
    (257.84, 502.04),
    (274.56, 515.9),
    (291.28, 529.76),
    (309.76, 517.22),
    (328.24, 504.68),
    (346.72, 492.14),
    (365.2, 479.6),
    (366.3, 453.86),
    (367.4, 428.12),
    (368.5, 402.38),
    (369.6, 376.64),
    (370.04, 350.9),
    (370.48, 325.16),
    (370.92, 299.42),
    (371.36, 273.68),
    (380.6, 251.9),
    (389.84, 230.12),
    (399.08, 208.34),
    (408.32, 186.56),
    (433.4, 183.04),
    (458.48, 179.52),
    (483.56, 176.0),
    (508.64, 172.48),
    (535.04, 172.7),
    (561.44, 172.92),
    (587.84, 173.14),
    (614.24, 173.36),
    (639.98, 173.36),
    (665.72, 173.36),
    (691.46, 173.36),
    (717.2, 173.36),
    (743.38, 174.24),
    (769.56, 175.12),
    (795.74, 176.0),
    (821.92, 176.88),
    (836.44, 195.58),
    (850.96, 214.28),
    (865.48, 232.98),
    (880.0, 251.68),
    (874.72, 275.44),
    (869.44, 299.2),
    (864.16, 322.96),
    (858.88, 346.72),
    (835.56, 353.54),
    (812.24, 360.36),
    (788.92, 367.18),
    (765.6, 374.0),
    (739.58, 373.34),
    (713.68, 372.68),
    (687.72, 372.02),
    (661.76, 371.36),
    (636.9, 375.1),
    (612.04, 378.84),
    (587.18, 382.58),
    (562.32, 386.32),
    (553.96, 394.68),
    (545.6, 403.04),
    (537.24, 411.4),
    (528.88, 419.76),
    (531.3, 443.3),
    (533.72, 466.84),
    (536.14, 490.38),
    (538.56, 513.92),
    (561.88, 520.74),
    (585.2, 527.56),
    (608.52, 534.38),
    (631.84, 541.2),
    (657.8, 540.98),
    (683.76, 540.76),
    (709.72, 540.54),
    (735.68, 540.32),
    (759.88, 545.38),
    (784.08, 550.44),
    (808.28, 555.5),
    (832.48, 560.56),
    (843.26, 581.68),
    (854.04, 602.8),
    (864.82, 623.92),
    (875.6, 645.04),
    (875.6, 670.78),
    (875.6, 696.52),
    (875.6, 722.26),
    (875.6, 748.0),
    (874.5, 773.96),
    (873.4, 799.92),
    (872.3, 825.88),
    (871.2, 851.84),
    (852.5, 863.94),
    (833.8, 876.04),
    (815.1, 888.14),
    (796.4, 900.24),
    (773.72, 893.16),
    (751.08, 886.16),
    (728.42, 879.12),
    (705.76, 872.08),
    (699.6, 848.32),
    (693.44, 824.56),
    (689.96, 799.92),
    (685.96, 775.28),
    (682.22, 750.64),
    (678.48, 726.0),
    (658.0, 716.58),
    (638.0, 707.08),
    (617.76, 697.62),
    (597.52, 688.16),
    (581.9, 705.32),
    (566.28, 722.48),
    (550.66, 739.64),
    (535.04, 756.8),
    (530.86, 781.66),
    (526.68, 806.52),
    (522.5, 831.38),
    (518.32, 856.24),
    (497.64, 865.92),
    (476.96, 875.6),
    (456.28, 885.28),
    (435.6, 894.96),
    (413.6, 884.18),
    (391.6, 873.4),
    (369.6, 862.62),
    (347.6, 851.84),
    (329.96, 833.8),
    (311.96, 815.76),
    (294.14, 797.72),
    (276.32, 779.68),
    (258.72, 761.08),
    (241.12, 742.48),
    (223.52, 723.88),
    (205.92, 705.28),
    (187.58, 688.02),
    (169.24, 670.76),
    (151.06, 653.5),
    (132.88, 636.24),
    (126.06, 606.76),
    (100, 400),




]

biriyani = 0

class NITRO():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.img = BOOST
        self.width = self.img.get_width()
        self.height = self.img.get_height()
        self.rect = pygame.Rect(self.x,self.y,self.width,self.height)
        self.pos = pygame.math.Vector2(self.x, self.y)
    
    def draw(self, win):
        global nitro_appear
        if nitro_appear == True:
            win.blit(self.img,(self.x, self.y))

        




class CRATE():
    def __init__(self, x, y):
        self.img = weapon_crate
        self.x = x
        self.y = y
        self.width = self.img.get_width()
        self.height = self.img.get_height()
        #self.rect = pygame.Rect(self.x, self.y)
    
    def draw(self, win):
        global biriyani
        biriyani +=1
        #win.blit(self.img, (self.x, self.y))

class GAMEINFO():
    LEVELS = 5
    def __init__(self, level=1):
        self.level = level
        self.started = False
        self.level_start_time = 0

    
    def next_level(self):
        self.level += 1
        self.started = False
        
        global nitro_appear
        global nitro_active
        nitro_active = False
        nitro_appear = True
        global nitro
        nitro_pos = random.choice(nitro_spawn_list)
        nitro = NITRO(*nitro_pos)
        

        
    def reset(self):
        self.level = 1
        self.started = False
        self.level_start_time = 0
        
        
        global nitro_appear
        nitro_appear = True
        global nitro_active
        nitro_active = False
        global nitro
        nitro_pos = random.choice(nitro_spawn_list)
        nitro = NITRO(*nitro_pos)
        
    def game_finish(self):
        return self.level > self.LEVELS
    
    def start_level(self):
        self.started = True
        self.level_start_time = time.time()
        
        

        
    def get_level_time(self):
        if not self.started:
            return 0
        return round(time.time() - self.level_start_time, 1)






weapon_crate = pygame.image.load('Graphics/weapon_crate.png')

pygame.mixer.init()
sound_crash = pygame.mixer.Sound('Sound/car_crash_sound.mp3')
sound_drive = pygame.mixer.Sound('Sound/car_sound.mp3')
sound_drive.set_volume(0.4)
sound_crash.set_volume(0.6)
sound_drive.play(-1)

class EXHAUST:
    def __init__(self, car):
        self.car = car
        self.frame = 0
        self.timer = 0

    def draw(self, win):

        if not nitro_active:
            return

        # -----------------------------
        # Animate flame
        # -----------------------------
        self.timer += 1

        if self.timer >= 3:
            self.timer = 0
            self.frame = (self.frame + 1) % len(EXHAUST_FRAMES)

        # -----------------------------
        # Car angle
        # -----------------------------
        rad = math.radians(self.car.angle)

        # -----------------------------
        # Exhaust position
        # -----------------------------
        exhaust_distance = self.car.img.get_height() / 2 + 5

        exhaust_x = (
            self.car.x +
            math.sin(rad) * exhaust_distance
        )

        exhaust_y = (
            self.car.y +
            math.cos(rad) * exhaust_distance
        )

        # -----------------------------
        # Flame
        # -----------------------------
        flame = EXHAUST_FRAMES[self.frame]

        # -----------------------------
        # Rotate flame
        # -----------------------------
        #
        # The car's angle is measured from
        # the UP direction.
        #
        # The flame needs to point backwards,
        # so add 180 degrees.
        #
        flame_angle = self.car.angle + 180

        rotated_flame = pygame.transform.rotate(
            flame,
            flame_angle
        )

        # -----------------------------
        # Draw flame
        # -----------------------------
        flame_rect = rotated_flame.get_rect(
            center=(exhaust_x, exhaust_y)
        )

        win.blit(rotated_flame, flame_rect)






class ABSTRACT_CAR:
    def __init__(self, max_vel, rotation_vel):
        self.img = self.IMG
        self.max_vel = max_vel
        self.vel = 0
        self.rotation_vel = rotation_vel
        self.angle = 0
        self.x, self.y = self.START_POS
        self.acceleration = 0.1
        self.saved_x = self.x
        self.saved_y = self.y
        self.pos = pygame.math.Vector2(self.x, self.y)
        
        

        
        
    def rotate(self, left=False, right=False):
        if left:
            self.angle += self.rotation_vel
        elif right:
            self.angle -= self.rotation_vel
            
    def draw(self, win): 
        rotated_image = pygame.transform.rotate(self.img, self.angle) 
        win.blit( 
            rotated_image, 
            ( 
                self.x - rotated_image.get_width() / 2, 
                self.y - rotated_image.get_height() / 2 
            ) 
        )
        
    def get_mask(self):
        rotated_image = pygame.transform.rotate(self.img, self.angle)
        return pygame.mask.from_surface(rotated_image)


    def move(self):
        radian = math.radians(self.angle)
        vertical = math.cos(radian) * self.vel
        horizontal = math.sin(radian) * self.vel
        
        self.y -= vertical
        self.x -= horizontal
        
        self.pos.x = self.x
        self.pos.y = self.y
        
        
    def move_forward(self):
        self.vel = min(self.vel + self.acceleration, self.max_vel)

        self.move()
        
    def move_backward(self):
        self.vel = max(self.vel - self.acceleration, -self.max_vel / 2)
        self.move()
        
        
    def reduce_speed(self):
        self.vel = max(self.vel - self.acceleration / 2, 0)
        self.move()
        
    def collide(self, mask, x=0, y=0):
        rotated_car = pygame.transform.rotate(self.img, self.angle)
        car_mask = pygame.mask.from_surface(rotated_car)
        
        offset = (
            int(self.x - rotated_car.get_width() / 2 - x),
            int(self.y - rotated_car.get_height() / 2 - y)
            )
        return mask.overlap(car_mask, offset)
    
    def reset(self):
        self.x, self.y = self.START_POS
        self.angle = 0
        self.vel = 0
    
        
class PLAYER_CAR(ABSTRACT_CAR):
    IMG = RED_CAR
    START_POS = (100, 360)


    
    def bounce(self):
        self.vel = -self.vel / 1.5
        self.move()
    
    def reset_stuck(self):
        self.vel = 0
        
        self.move()
        
        
    def move_player(self):
        keys = pygame.key.get_pressed()
        moved = False
        
        if keys[pygame.K_a]:
            self.rotate(left=True)
            
        if keys[pygame.K_d]:
            self.rotate(right=True)
            
        if keys[pygame.K_w]:
            moved = True
            self.move_forward()
        
        if keys[pygame.K_s]:
            moved = True
            self.move_backward()
            
        if keys[pygame.K_r]:
            self.return_to_saved_position()
            
        if not moved:
            self.reduce_speed()
            
        return moved
    
    def save_position(self):
        self.saved_x = self.x
        self.saved_y = self.y
    
    def return_to_saved_position(self):
        self.x = self.saved_x
        self.y = self.saved_y
        
def computer_car_collide(car):
    computer_finish_poi_collide = car.collide(FINISH_MASK, *FINISH_POSITION)
    if computer_finish_poi_collide != None:
        blit_text_center(WIN, MAIN_FONT, "GAME OVER GOOD LIITLE BOY")
        pygame.display.update()
        pygame.time.wait(5000)
        player_car.reset()
        computer_car.reset()
        computer_car2.reset()
        computer_car3.reset()
        computer_car4.reset()
        computer_car5.reset()
        game_info.reset()

def car_collision(car1, car2):
    mask1 = car1.get_mask()
    mask2 = car2.get_mask()

    image1 = pygame.transform.rotate(car1.img, car1.angle)
    image2 = pygame.transform.rotate(car2.img, car2.angle)

    offset = (
        int(car2.x - image2.get_width() / 2 -
            (car1.x - image1.get_width() / 2)),

        int(car2.y - image2.get_height() / 2 -
            (car1.y - image1.get_height() / 2))
    )

    return mask1.overlap(mask2, offset)

   
def handle_collision(player_car, computer_car, computer_car2,
                      computer_car3, computer_car4, computer_car5):
    if player_car.collide(TRACK_BORDER_MASK) != None:
        sound_crash.play()
        player_car.bounce()
    
    global nitro_active, nitro_start_time, nitro_appear

    if player_car.pos.distance_to(nitro.pos) < 50:
        if not nitro_active:
            nitro_active = True
            nitro_appear = False
            nitro_start_time = pygame.time.get_ticks()
            player_car.max_vel = 6
            player_car.vel = 6
            sound_drive.set_volume(1.8)


    if nitro_active:
        current_time = pygame.time.get_ticks()

        if current_time - nitro_start_time >= 1500:
            nitro_active = False
            player_car.max_vel = 4
            sound_drive.set_volume(0.4)
            
        
        

    

        
    computer_car_collide(computer_car)
    computer_car_collide(computer_car2)
    computer_car_collide(computer_car3)
    computer_car_collide(computer_car4)
    computer_car_collide(computer_car5)
    

        
    
    finish_poi = player_car.collide(FINISH_MASK, *FINISH_POSITION)
    if finish_poi != None:
        if finish_poi[1] == 0:
            player_car.bounce()
            
        else:
            game_info.next_level()
            player_car.reset()
            computer_car.next_level(game_info.level)
            computer_car2.next_level(game_info.level)
            computer_car3.next_level(game_info.level)
            computer_car4.next_level(game_info.level)
            computer_car5.next_level(game_info.level)
            print("You won!")
            

    
class COMPUTER_CAR(ABSTRACT_CAR):
    IMG = PURPLE_CAR
    START_POS = (130, 360)
    
    def __init__(self, max_vel, rotation_vel, path=[]):
        super().__init__(max_vel, rotation_vel)
        self.path = path
        self.current_point = 0
        self.vel = max_vel
    

            
    def draw(self, win):
        super().draw(win)

    
    def calculate_angle(self):
        target_x, target_y = self.path[self.current_point]
        x_diff = target_x - self.x
        y_diff = target_y - self.y

        desired_angle = math.degrees(math.atan2(-x_diff, -y_diff))

        difference_in_angle = (self.angle - desired_angle) % 360
        if difference_in_angle > 180:
            difference_in_angle -= 360

        if difference_in_angle > 0:
            self.angle -= min(self.rotation_vel, abs(difference_in_angle))
        else:
            self.angle += min(self.rotation_vel, abs(difference_in_angle))


        turn_sharpness = min(abs(difference_in_angle), 90) / 90
        self.vel = self.max_vel * (1 - 0.7 * turn_sharpness)

    def update_path_point(self):
        target = self.path[self.current_point]
        dist = math.hypot(target[0] - self.x, target[1] - self.y)
        if dist < 25:
            self.current_point += 1
        
        
            
    def move(self):
        if self.current_point >= len(self.path):
            return
        self.calculate_angle()
        self.update_path_point()
        super().move()
        
    def next_level(self, level):
        self.reset()
        self.max_vel += (level - 1) * 0.2
        self.vel = self.max_vel
        self.current_point = 0
        
    def reset(self):
        super().reset()
        self.current_point = 0
        
class COMPUTER_CAR2(COMPUTER_CAR):
    IMG = PURPLE_CAR
    START_POS = (70,360)
    
    
class COMPUTER_CAR3(COMPUTER_CAR):
    IMG = PURPLE_CAR
    START_POS = (70,300)

class COMPUTER_CAR4(COMPUTER_CAR):
    IMG = PURPLE_CAR
    START_POS = (100,300)
    
class COMPUTER_CAR5(COMPUTER_CAR):
    IMG = PURPLE_CAR
    START_POS = (130,300)
    
        
    
    
def draw(win, images,player_car, computer_car, computer_car2,
         computer_car3, computer_car4, computer_car5, game_info):
    for img, pos in images:
        win.blit(img, pos)
        
    level_text = MAIN_FONT.render(f"Level: {game_info.level}", 1, (255, 255, 255))
    win.blit(level_text, (10, HEIGHT - level_text.get_height() - 70))
    
    time_text = MAIN_FONT.render(
        f"Time: {game_info.get_level_time():.1f}s", 1, (255, 255, 255))
    win.blit(time_text, (10, HEIGHT - time_text.get_height() - 40))
    
    vel_text = MAIN_FONT.render(
        f"Vel: {player_car.vel:.1f} px/s", 1, (255, 255, 255)
    )
    win.blit(vel_text, (10, HEIGHT - vel_text.get_height() - 10))



    computer_car.draw(win)
    computer_car2.draw(win)
    computer_car3.draw(win)
    computer_car4.draw(win)
    computer_car5.draw(win)
    
    nitro.draw(win)
    
    player_car.draw(win)
    player_exhaust.draw(win)

    pygame.display.update()

       
running = True
clock = pygame.time.Clock()
images = [(GRASS, (0, 0)), (TRACK, (0, 0))]

player_car = PLAYER_CAR(4, 4)
player_exhaust = EXHAUST(player_car)

computer_car = COMPUTER_CAR(2.9, 4, PATH)
computer_car2 = COMPUTER_CAR2(3, 4, PATH_2)
computer_car3 = COMPUTER_CAR3(2.8, 4, PATH_3)
computer_car4 = COMPUTER_CAR4(2.3, 4, PATH_4)
computer_car5 = COMPUTER_CAR5(2.5, 4, PATH_5)


game_info = GAMEINFO()


last_save = pygame.time.get_ticks()
save_interval = 2000
crate = CRATE(800, 200)


nitro_spawn_list = [(179, 140), (394, 152), (835, 600), (396, 900), (737, 400)]
nitro_pos = random.choice(nitro_spawn_list)
nitro = NITRO(*nitro_pos)
nitro_appear = True
nitro_active = False
nitro_start_time = 0



while running == True:
    clock.tick(FPS)
    draw(WIN, images, player_car, computer_car, computer_car2,
         computer_car3, computer_car4, computer_car5, game_info)
    
    while not game_info.started:
        blit_text_center(WIN, MAIN_FONT, f"Press any key to start level {game_info.level}!")
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            if event.type == pygame.KEYDOWN:
                game_info.start_level()
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                running = False
                sys.exit()
                
        

                

                
    current_time = pygame.time.get_ticks()
    if current_time - last_save >= save_interval:
        player_car.save_position()
        last_save = current_time




    player_car.move_player()
    computer_car.move()
    computer_car2.move()
    computer_car3.move()
    computer_car4.move()
    computer_car5.move()
    
    handle_collision(player_car, computer_car, computer_car2,
                      computer_car3, computer_car4, computer_car5)
    
    if game_info.game_finish():
        blit_text_center(WIN, MAIN_FONT, "You won the game!")
        pygame.display.update()
        pygame.time.wait(5000)

        player_car.reset()
        computer_car.reset()
        computer_car2.reset()
        computer_car3.reset()
        computer_car4.reset()
        computer_car5.reset()
        game_info.reset()