import random
import pygame
from .settings import ROAD_LEFT, ROAD_RIGHT, CAR_W, CAR_H, LANES
from .player import draw_car

ENEMY_COLORS = [(220, 65, 70), (245, 190, 55), (65, 190, 120), (175, 100, 220)]

class Enemy:
    def __init__(self, y=-CAR_H):
        lane_width = (ROAD_RIGHT - ROAD_LEFT) // LANES
        lane = random.randrange(LANES)
        self.rect = pygame.Rect(ROAD_LEFT + lane * lane_width + (lane_width-CAR_W)//2,
                                y, CAR_W, CAR_H)
        self.color = random.choice(ENEMY_COLORS)

    def update(self, speed):
        self.rect.y += speed

    def draw(self, surface):
        draw_car(surface, self.rect, self.color)
