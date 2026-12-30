from textures import *
import random, sys


pg.init()

Rect = pg.Rect
pg.display.set_caption('pyRally')
WIDTH, HEIGHT = 1200, 800
SCREEN = pg.display.set_mode((WIDTH, HEIGHT))
FPS = 60

car_img = car_img_lib[0]
car_pos_x = WIDTH/2-car_img.get_width()/2
car_pos_y = 700
car_pos = (car_pos_x, car_pos_y)
car_turn_speed = 7
car_color_id = 0

scroll_speed = 25
ROAD_H = 25
ROAD_SPAWN_Y = -30
ROAD_END_Y = HEIGHT + 25
road_w = 400
road_w_weight = 20
new_road_offset = 0
current_road_offset = 0
offset_step = 5

current_shrink_weight = 0
new_shrink_weight = 0
shrink_weight_array = [-100,100]
shrink_step = 5

PLAYFIELD_W = WIDTH - road_w
foliage_spawn_chance = 5
pickup_spawn_chance = 5
pickup_value = 10

ingame_time = 0
difficulty = 0
difficulty_max = 250
points = 0
points_record = 0

font_20 = pg.font.Font("freesansbold.ttf", 20)
font_30 = pg.font.Font("freesansbold.ttf", 30)
font_40 = pg.font.Font("freesansbold.ttf", 40)


class RoadSegment():
    def __init__(self,x,y,width,height):
        self.width = width
        self.rect = Rect((WIDTH / 2 - width / 2) + x, y, width, height)
        self.side = roadside_img_lib[random.randint(0,len(roadside_img_lib)-1)]
        self.foliage_spawnpoint_x = 0
        self.pickup_spawnpoint_x = 0
        self.spawned_foliage = None
        self.spawned_pickup = None
        self.onscreen = False

    def update(self):
        self.rect.y += scroll_speed
        pg.draw.rect(SCREEN, color_road, self.rect)
        SCREEN.blit(self.side, self.rect)
        SCREEN.blit(pg.transform.flip(self.side,True,False),(self.rect.x+self.width-self.side.width,self.rect.y))

        if not self.onscreen and self.rect.y > 40 and self.rect.y < HEIGHT-100:
            self.onscreen = True
            if random.randint(0, foliage_spawn_chance) == 1:
                self.foliage_spawnpoint_x = random.randint(1, WIDTH-100)
                if SCREEN.get_at((self.foliage_spawnpoint_x,self.rect.y)) == color_grass:
                    self.spawned_foliage = nature_img_lib[random.randint(0, len(nature_img_lib) - 1)]

            if random.randint(0, pickup_spawn_chance) == 1:
                self.pickup_spawnpoint_x = random.randint(1, WIDTH-100)
                if SCREEN.get_at((self.pickup_spawnpoint_x,self.rect.y)) == color_road:
                    self.spawned_pickup = img_pickup

        if self.spawned_foliage != None:
            SCREEN.blit(self.spawned_foliage,(self.foliage_spawnpoint_x-self.spawned_foliage.get_width()/2, self.rect.y))

    def update_pickup(self):
        global points
        if self.rect.y > HEIGHT-5:
            self.spawned_pickup = None

        if self.spawned_pickup != None:
            if (SCREEN.get_at((self.pickup_spawnpoint_x + img_pickup.get_width()/2, self.rect.y)) != color_road):
                self.spawned_pickup = None
                points += pickup_value

            else: SCREEN.blit(self.spawned_pickup,(self.pickup_spawnpoint_x - self.spawned_pickup.get_width() / 2, self.rect.y))


road_array = []
clock = pg.time.Clock()

Game = True
Race = False
Crash = False
Menu = True
new_run = True

car_img_lib = car_img_full_lib[0]
default_car_pos_x = WIDTH/2-car_img.get_width()/2

while Game:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            Game = False
            break

    ######## MENU LOGIC ##########
    while Menu:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                Game = False
                break

        if new_run:
            new_run = False
            points = 0
            scroll_speed = 25
            current_road_offset = 0
            new_road_offset = 0
            difficulty = 0
            pg.draw.rect(SCREEN, color_grass, (0, 0, WIDTH, HEIGHT))

            road_array.clear()
            for i in range(40):
                road_array.append(
                    RoadSegment(0, HEIGHT - i * ROAD_H, road_w + random.randint(0, road_w_weight) - difficulty, ROAD_H))

            for road in road_array:
                road.update()

            car_img = car_img_lib[0]
            car_pos_x = default_car_pos_x
            car_pos = (car_pos_x, car_pos_y)

        keys = pg.key.get_just_released()
        if keys[pg.K_a]:
            if car_color_id > 0:
                car_color_id -= 1
                car_img_lib = car_img_full_lib[car_color_id]
        if keys[pg.K_d]:
            if car_color_id < 4:
                car_color_id += 1
                car_img_lib = car_img_full_lib[car_color_id]
        if keys[pg.K_SPACE]:
            Race = True
            Menu = False
        if keys[pg.K_ESCAPE]:
            Game = False
            break

        car_img = car_img_lib[0]
        SCREEN.blit(car_img, car_pos)


        SCREEN.blit(img_title, (WIDTH/2 - img_title.get_width()/2, 200))
        SCREEN.blit(font_40.render("GO! (Space)", True, color_white, None), (480, 400))
        SCREEN.blit(font_40.render("Exit (ESC)", True, color_white, None), (500, 450))
        SCREEN.blit(font_20.render("<< (A) Car colors (D) >>", True, color_white, None), (480, 650))
        SCREEN.blit(font_30.render("Record: " + str(points_record), True, color_white, None), (WIDTH/2-55, 25))


        pg.display.update()
        clock.tick(FPS)
    ###########################

    ###### RACE LOGIC #########
    while Race:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                Game = False
                break


        #clock
        clock.tick(FPS)
        ingame_time += 1
        if ingame_time % 20 == 0:
            #if difficulty < difficulty_max:
            #   difficulty += 1
            if Race:
                points += 1
        ###


        #keyboard inputs
        keys = pg.key.get_pressed()
        if keys[pg.K_a] and Race:
            car_img = car_img_lib[1]
            car_pos_x -= car_turn_speed
        if keys[pg.K_d] and Race:
            car_img = car_img_lib[2]
            car_pos_x += car_turn_speed
        if keys[pg.K_SPACE] and not Race:
            Race = True
            new_run = True

        keys = pg.key.get_just_released()
        if keys[pg.K_ESCAPE]:
            Menu = True
            Race = False
            new_run = True
        if keys[pg.K_a] or keys[pg.K_d]:
            car_img = car_img_lib[0]
        ###


        car_pos = (car_pos_x, car_pos_y)

        pg.draw.rect(SCREEN, color_grass, (0,0,WIDTH, HEIGHT))


        #getting how long the curve of the road is
        if random.randint(0,50) == 1:
            new_road_offset = random.randint(round((PLAYFIELD_W/2)*-1),round(PLAYFIELD_W/2))

        if current_road_offset < new_road_offset:
            current_road_offset += offset_step
            if current_road_offset > new_road_offset:
                current_road_offset = new_road_offset

        if current_road_offset > new_road_offset:
            current_road_offset -= offset_step
            if current_road_offset < new_road_offset:
                current_road_offset = new_road_offset
        ###

        #getting the shrinkage
        if random.randint(0,60) == 1:
            new_shrink_weight = shrink_weight_array[random.randint(0,len(shrink_weight_array)-1)]

        if current_shrink_weight < new_shrink_weight:
            current_shrink_weight += shrink_step
            if current_shrink_weight > new_shrink_weight:
                current_shrink_weight = new_shrink_weight

        if current_shrink_weight > new_shrink_weight:
            current_shrink_weight -= shrink_step
            if current_shrink_weight < new_shrink_weight:
                current_shrink_weight = new_shrink_weight

        ###

        #adding new road segment/removing old one
        for road in road_array:
            if road.rect.y >= ROAD_END_Y:
                road_array.append(RoadSegment(current_road_offset, ROAD_SPAWN_Y, road_w+random.randint(0,road_w_weight)-current_shrink_weight, ROAD_H))
                road_array.remove(road)

            road.update()
        ###

        #road collision
        if (SCREEN.get_at((car_pos_x+10,car_pos_y)) == color_grass
        or SCREEN.get_at((car_pos_x+car_img.get_width()-10, car_pos_y)) == color_grass):
            Race = False
            Crash = True
            scroll_speed = 0
            if points > points_record:
                points_record = points
        ###

        SCREEN.blit(car_img, car_pos)
        SCREEN.blit(font_20.render("Points: "+ str(points), True, color_white, None))
        SCREEN.blit(font_20.render("Record: " + str(points_record), True, color_white, None),(0,25))

        for road in road_array:
            if road.rect.y > 0 and road.rect.y < ROAD_END_Y:
                road.update_pickup()


        pg.display.update()
        ################################

    ###CAR CRASHED SCREEN ##########
    while Crash:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                Game = False
                break

        #SCREEN.blit(font_80.render("CRASHED!", True, color_red, color_black), (400, 300))
        SCREEN.blit(img_totaled,(WIDTH/2-img_totaled.get_width()/2,HEIGHT/2-img_totaled.get_height()/2))

        keys = pg.key.get_just_released()
        if keys[pg.K_SPACE]:
            Menu = True
            Crash = False
            new_run = True
        if keys[pg.K_ESCAPE]:
            Game = False
            break


        clock.tick(FPS)
        pg.display.update()


    pg.display.update()
    ###################################

pg.quit()
sys.exit()