import pygame
import random
import math
import sys


width,height=600,800
FPS=60
SPAWN_EVERY_MS=900

MIN_SPAWN_MS=350
SPAWN_ACCEL=0.995

BALOON_MIN_R,BALOON_MAX_R=22,42
BALOON_MIN_SPEED,BALOON_MAX_SPEED=1.2,2.6

BALOON_COLOURS=[
    (244,67,54),
    (233,30,99),
    (156,39,176),
    (103,58,183),
    (63,81,181),
    (33,150,243),
    (0,188,212),
    (0,150,136),
    (76,175,80),
    (139,195,74),
    (255,235,59),
    (255,139,7),
    (255,152,0),
    
]


class balloon:
    def __init__(self):
        self.r=random.randint(BALOON_MIN_R,BALOON_MAX_R)
        self.x=random.randint(self.r+10,width -self.r-10)
        self.y=height + self.r +random.randint(10,60)
        self.speed=random.uniform(BALOON_MIN_SPEED,BALOON_MAX_SPEED)
        self.color=random.choice (BALOON_COLOURS)

        self.sway_phase=random.uniform(0,math.tau)
        self.sway_speed=random.uniform(0.005,0.015)
        self.sway_ampl=random.uniform(8,18)

    def update(self):
        self.y-=self.speed

        self.sway_phase+=self.sway_speed
        self.x+=math.cos(self.sway_phase)*0.6

    def is_offscreen(self):
        return self.y+self.r<-40
    
    def contains_point(self,px,py):

        return (px - self.x)**2 + (py - self.y)**2 <= self.r**2
    
    def draw(self,surf):

        string_len=int(self.r*1.8)
        end_y=int(self.y + self.r +string_len)
        pygame.draw.line(surf, (60, 60, 60), (int(self.x), int(self.y + self.r - 5)), (int(self.x), end_y), 2)

        pygame.draw.circle(surf,self.color,(int(self.x),int(self.y)),self.r)
        highlight_pos=(int(self.x-self.r*0.35),int(self.y-self.r*0.35))
        

