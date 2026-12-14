import pygame
from .settings import CAR_W, CAR_H, ROAD_LEFT, ROAD_RIGHT

class Player:
    def __init__(self, color, lane=1):
        self.color = color
        self.rect = pygame.Rect(0, 0, CAR_W, CAR_H)
        self.rect.centerx = ROAD_LEFT + lane * (ROAD_RIGHT - ROAD_LEFT) // 3 + (ROAD_RIGHT - ROAD_LEFT) // 6
        self.rect.bottom = 650
        self.speed = 6

    def move(self, direction):
        self.rect.x += direction * self.speed
        self.rect.left = max(ROAD_LEFT + 8, self.rect.left)
        self.rect.right = min(ROAD_RIGHT - 8, self.rect.right)

    def draw(self, surface):
        draw_car(surface, self.rect, self.color, player=True)

def draw_car(surface, rect, color, player=False):
    # Простая пиксельная машина, нарисованная прямоугольниками без внешних изображений.
    pygame.draw.rect(surface, (15, 15, 20), rect)
    body = rect.inflate(-6, -4)
    pygame.draw.rect(surface, color, body)
    pygame.draw.rect(surface, (185, 225, 240), (rect.x + 9, rect.y + 10, rect.w - 18, 13))
    pygame.draw.rect(surface, (35, 55, 75), (rect.x + 8, rect.y + 30, rect.w - 16, 12))
    pygame.draw.rect(surface, (255, 245, 170), (rect.x + 5, rect.y + 3, 7, 5))
    pygame.draw.rect(surface, (255, 245, 170), (rect.right - 12, rect.y + 3, 7, 5))
    pygame.draw.rect(surface, (210, 45, 45), (rect.x + 5, rect.bottom - 7, 7, 4))
    pygame.draw.rect(surface, (210, 45, 45), (rect.right - 12, rect.bottom - 7, 7, 4))
