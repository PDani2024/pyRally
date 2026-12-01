import pygame as pg

def scale_img(img,factor):
    size = round(img.get_width()*factor), round(img.get_height()*factor)
    return pg.transform.scale(img,size)