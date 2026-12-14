import pygame
from .settings import WIDTH, HEIGHT, ROAD_LEFT, ROAD_RIGHT, LANES

class Road:
    def __init__(self):
        self.offset = 0

    def update(self, speed):
        self.offset = (self.offset + speed) % 80

    def draw(self, surface):
        surface.fill((35, 115, 55))
        pygame.draw.rect(surface, (55, 55, 62), (ROAD_LEFT, 0, ROAD_RIGHT-ROAD_LEFT, HEIGHT))
        pygame.draw.rect(surface, (230, 230, 210), (ROAD_LEFT, 0, 5, HEIGHT))
        pygame.draw.rect(surface, (230, 230, 210), (ROAD_RIGHT-5, 0, 5, HEIGHT))
        lane_width = (ROAD_RIGHT-ROAD_LEFT)//LANES
        for lane in range(1, LANES):
            x = ROAD_LEFT + lane*lane_width
            for y in range(-80 + self.offset, HEIGHT, 80):
                pygame.draw.rect(surface, (220, 220, 190), (x-2, y, 4, 42))
        # пиксельные обочины
        for y in range(0, HEIGHT, 48):
            pygame.draw.rect(surface, (245, 220, 100), (25, y, 18, 8))
            pygame.draw.rect(surface, (245, 220, 100), (WIDTH-43, y+20, 18, 8))
