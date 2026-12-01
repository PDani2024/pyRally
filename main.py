from random import Random

import pygame as pg
from textures import *
import os, random, sys

Rect = pg.Rect
pg.init()

pg.display.set_caption('pyRally')
WIDTH, HEIGHT = 800, 800
SCREEN = pg.display.set_mode((WIDTH, HEIGHT))
FPS = 60

car_img = car_img_lib[0]
car_pos_x = WIDTH/2-car_img.get_width()/2
car_pos_y = 700
car_speed = 25

road_w = 400
ROAD_H = 25
ROAD_SPAWN_Y = -30
ROAD_END_Y = HEIGHT +25
new_road_offset = 0
current_road_offset = 0
offset_step = 2


difficulty = 0


class RoadSegment():
    def __init__(self,x,y,width,height):
        self.width = width
        self.rect = Rect((WIDTH / 2 - road_w / 2) + x, y, width, height)
        self.side = road_side_img

    def update(self):
        self.rect.y += car_speed
        pg.draw.rect(SCREEN, color_road, self.rect)
        #pg.draw.rect(SCREEN, (random.randint(0,255),random.randint(0,255),random.randint(0,255)), self.rect)
        SCREEN.blit(self.side, self.rect)
        SCREEN.blit(pg.transform.flip(self.side,True,False),(self.rect.x+self.width-self.side.width,self.rect.y))


road_array = []
for i in range(40):
    road_array.append(RoadSegment(0,HEIGHT-i*ROAD_H,road_w,ROAD_H))

for road in road_array:
    print(road.rect.y)


clock = pg.time.Clock()
Game = True
while Game:

    clock.tick(FPS)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            Game = False
            break



    car_pos = (car_pos_x, car_pos_y)

    keys = pg.key.get_pressed()
    if keys[pg.K_a]:
        car_img = car_img_lib[1]
        car_pos_x -= 5
    if keys[pg.K_d]:
        car_img = car_img_lib[2]
        car_pos_x += 5
    if keys[pg.K_ESCAPE]:
        Game = False


    keys = pg.key.get_just_released()
    if keys[pg.K_a] or keys[pg.K_d]:
        car_img = car_img_lib[0]



    pg.draw.rect(SCREEN, color_grass, (0,0,WIDTH, HEIGHT))

    if new_road_offset == current_road_offset:
        new_road_offset = random.randint(round((WIDTH/2)*-1),round(WIDTH/2))

    if current_road_offset < new_road_offset:
        current_road_offset += offset_step
        if current_road_offset > new_road_offset:
            current_road_offset = new_road_offset

    if current_road_offset > new_road_offset:
        current_road_offset -= offset_step
        if current_road_offset < new_road_offset:
            current_road_offset = new_road_offset




    for road in road_array:
        if road.rect.y >= ROAD_END_Y:
            road_array.append(RoadSegment(current_road_offset, ROAD_SPAWN_Y, road_w, ROAD_H))
            road_array.remove(road)

        road.update()

    SCREEN.blit(car_img, car_pos)

    pg.display.update()


pg.quit()
sys.exit()