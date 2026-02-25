# core/food.py
import random
import pygame
from utils.config import GRID_SIZE, GRID_WIDTH, GRID_HEIGHT, RED

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.randomize_position()
    
    def randomize_position(self):
        """随机生成新位置"""
        self.position = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1)
        )
    
    def draw(self, surface):
        """绘制食物"""
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        
        # 绘制圆形食物
        pygame.draw.circle(
            surface, 
            RED,
            (x + GRID_SIZE // 2, y + GRID_SIZE // 2),
            GRID_SIZE // 2 - 2
        )
        
        # 高光效果
        pygame.draw.circle(
            surface,
            (255, 200, 200),
            (x + GRID_SIZE // 3, y + GRID_SIZE // 3),
            GRID_SIZE // 6
        )