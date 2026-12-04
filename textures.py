import utils as u

car_img_lib = [u.scale_img(u.pg.image.load('img/CAR1_M.png'),0.4),
               u.scale_img(u.pg.image.load('img/CAR1_L.png'),0.4),
               u.scale_img(u.pg.image.load('img/CAR1_R.png'),0.4),]

roadside_img_lib = [u.pg.image.load('img/ROADSIDE.png'),
                     u.pg.image.load('img/ROADSIDE2.png')]

nature_img_lib = [u.scale_img(u.pg.image.load('img/NATURE1.png'),0.4),
                  u.scale_img(u.pg.image.load('img/NATURE2.png'),0.4),]

color_road = (31, 34, 37)
color_grass = (44,146,35)
color_red = (255,0,0)
color_white = (255,255,255)
color_black = (0,0,0)


