import random
import pygame
from .settings import WIDTH, HEIGHT, FPS, COLORS, DIFFICULTY_SPEED
from .road import Road
from .player import Player
from .enemy import Enemy
from .records import load_records, save_result

class SpeedRaceGame:
    def __init__(self, player_name="Player", difficulty="normal", start_speed=5):
        pygame.init()
        pygame.display.set_caption("Speed Race: Pixel Highway")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 34)
        self.big_font = pygame.font.Font(None, 58)
        self.player_name = player_name
        self.difficulty = difficulty
        self.base_speed = max(2, int(start_speed), DIFFICULTY_SPEED[difficulty])
        self.state = "menu"
        self.selected_car = 0
        self.car_names = list(COLORS.keys())
        self.road = Road()
        self.player = None
        self.enemies = []
        self.score = 0
        self.spawn_timer = 0
        self.speed = self.base_speed
        self.saved = False

    def text(self, message, y, font=None, color=(255,255,255)):
        image = (font or self.font).render(message, True, color)
        self.screen.blit(image, image.get_rect(center=(WIDTH//2, y)))

    def start_game(self):
        self.player = Player(COLORS[self.car_names[self.selected_car]])
        self.enemies = []
        self.score = 0
        self.speed = self.base_speed
        self.spawn_timer = 0
        self.saved = False
        self.state = "playing"

    def finish_game(self):
        self.state = "gameover"
        if not self.saved:
            save_result(self.player_name, self.score, self.difficulty)
            self.saved = True

    def draw_menu(self):
        self.screen.fill((18, 25, 38))
        self.text("SPEED RACE", 125, self.big_font, (255, 220, 90))
        self.text("PIXEL HIGHWAY", 170, self.font, (130, 205, 255))
        self.text("ENTER - START RACE", 285)
        self.text("LEFT / RIGHT - SELECT CAR", 335)
        self.text(f"CAR: {self.car_names[self.selected_car]}", 405, self.font, COLORS[self.car_names[self.selected_car]])
        self.text("R - RECORDS", 485)
        self.text("ESC - QUIT", 535)

    def draw_records(self):
        self.screen.fill((18, 25, 38))
        self.text("TOP 10 RECORDS", 90, self.big_font, (255, 220, 90))
        records = load_records()
        if not records:
            self.text("Пока рекордов нет", 180)
        for i, record in enumerate(records[:10]):
            self.text(f"{i+1}. {record['player']}  -  {record['score']}", 160+i*42, self.font)
        self.text("ESC - BACK", 650)

    def draw_gameover(self):
        self.screen.fill((18, 25, 38))
        self.text("GAME OVER", 210, self.big_font, (255, 90, 90))
        self.text(f"SCORE: {self.score}", 290)
        self.text("ENTER - PLAY AGAIN", 390)
        self.text("ESC - MENU", 445)

    def update_game(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player.move(-1)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player.move(1)

        self.speed = self.base_speed + self.score // 500
        self.road.update(self.speed)
        self.spawn_timer += 1
        if self.spawn_timer >= max(24, 75 - self.speed * 4):
            self.enemies.append(Enemy())
            self.spawn_timer = 0

        for enemy in self.enemies:
            enemy.update(self.speed)
            if self.player.rect.colliderect(enemy.rect):
                self.finish_game()
                return
        self.enemies = [enemy for enemy in self.enemies if enemy.rect.top < HEIGHT]
        self.score += 1

    def draw_game(self):
        self.road.draw(self.screen)
        for enemy in self.enemies:
            enemy.draw(self.screen)
        self.player.draw(self.screen)
        pygame.draw.rect(self.screen, (20, 20, 28), (0, 0, WIDTH, 48))
        self.screen.blit(self.font.render(f"SCORE: {self.score}", True, (255,255,255)), (14, 12))
        self.screen.blit(self.font.render(f"SPEED: {self.speed}", True, (255,220,90)), (330, 12))

    def run(self):
        running = True
        while running:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if self.state == "menu":
                        if event.key == pygame.K_RETURN:
                            self.start_game()
                        elif event.key == pygame.K_LEFT:
                            self.selected_car = (self.selected_car - 1) % len(self.car_names)
                        elif event.key == pygame.K_RIGHT:
                            self.selected_car = (self.selected_car + 1) % len(self.car_names)
                        elif event.key == pygame.K_r:
                            self.state = "records"
                        elif event.key == pygame.K_ESCAPE:
                            running = False
                    elif self.state == "playing" and event.key == pygame.K_ESCAPE:
                        self.state = "menu"
                    elif self.state == "gameover":
                        if event.key == pygame.K_RETURN:
                            self.start_game()
                        elif event.key == pygame.K_ESCAPE:
                            self.state = "menu"
                    elif self.state == "records" and event.key == pygame.K_ESCAPE:
                        self.state = "menu"

            if self.state == "menu":
                self.draw_menu()
            elif self.state == "playing":
                self.update_game()
                if self.state == "playing":
                    self.draw_game()
                else:
                    self.draw_gameover()
            elif self.state == "gameover":
                self.draw_gameover()
            elif self.state == "records":
                self.draw_records()

            pygame.display.flip()
        pygame.quit()
