import argparse
import pygame
from game.game import SpeedRaceGame

def parse_args():
    parser = argparse.ArgumentParser(description="Speed Race: Pixel Highway")
    parser.add_argument("--player", default="Player", help="Имя игрока")
    parser.add_argument("--difficulty", choices=["easy", "normal", "hard"], default="normal")
    parser.add_argument("--speed", type=int, default=5, help="Начальная скорость дороги")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    SpeedRaceGame(player_name=args.player, difficulty=args.difficulty,
                  start_speed=args.speed).run()
