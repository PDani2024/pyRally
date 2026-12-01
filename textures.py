import utils as u

car_scale = 0.4
grass_scale = 4

car_img_lib = [u.scale_img(u.pg.image.load('img/CAR1_M.png'),car_scale),
               u.scale_img(u.pg.image.load('img/CAR1_L.png'),car_scale),
               u.scale_img(u.pg.image.load('img/CAR1_R.png'),car_scale),]

grass_img = u.scale_img(u.pg.image.load('img/GRASS.png'),grass_scale)

color_road = (31, 34, 37)
color_grass = (44,146,35)

road_side_img = u.pg.image.load('img/ROADSIDE.png')

