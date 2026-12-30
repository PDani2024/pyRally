import pygame as pg

def scale_img(img,factor):
    size = round(img.get_width()*factor), round(img.get_height()*factor)
    return pg.transform.scale(img,size)

img_totaled = pg.image.load('img/Totaled.png')

img_title = pg.image.load('img/Title.png')

img_pickup = pg.image.load('img/Pickup.png')

car_img_lib1 =  [scale_img(pg.image.load('img/CAR1_M.png'),0.4),
                 scale_img(pg.image.load('img/CAR1_L.png'),0.4),
                 scale_img(pg.image.load('img/CAR1_R.png'),0.4),]
car_img_lib2 =  [scale_img(pg.image.load('img/CAR2_M.png'),0.4),
                 scale_img(pg.image.load('img/CAR2_L.png'),0.4),
                 scale_img(pg.image.load('img/CAR2_R.png'),0.4),]
car_img_lib3 =  [scale_img(pg.image.load('img/CAR3_M.png'),0.4),
                 scale_img(pg.image.load('img/CAR3_L.png'),0.4),
                 scale_img(pg.image.load('img/CAR3_R.png'),0.4),]
car_img_lib4 =  [scale_img(pg.image.load('img/CAR4_M.png'),0.4),
                 scale_img(pg.image.load('img/CAR4_L.png'),0.4),
                 scale_img(pg.image.load('img/CAR4_R.png'),0.4),]
car_img_lib5 =  [scale_img(pg.image.load('img/CAR5_M.png'),0.4),
                 scale_img(pg.image.load('img/CAR5_L.png'),0.4),
                 scale_img(pg.image.load('img/CAR5_R.png'),0.4),]

car_img_full_lib = [car_img_lib1, car_img_lib2, car_img_lib3, car_img_lib4, car_img_lib5]

car_img_lib = car_img_full_lib[0]

roadside_img_lib = [pg.image.load('img/ROADSIDE.png'),
                    pg.image.load('img/ROADSIDE2.png')]

nature_img_lib = [scale_img(pg.image.load('img/NATURE1.png'),0.4),
                  scale_img(pg.image.load('img/NATURE2.png'),0.4),]

color_road = (31, 34, 37)
color_grass = (44,146,35)
color_red = (255,0,0)
color_blue = (0,0,200)
color_white = (255,255,255)
color_black = (0,0,0)




