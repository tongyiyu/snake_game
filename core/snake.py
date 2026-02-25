# core/snake.py
GRID_WIDTH = 20
GRID_HEIGHT = 20

class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        self.body = [(start_x, start_y)]
        self.direction = (0, -1)  # 向上

import pygame
from utils.config import GRID_SIZE, UP, DOWN, LEFT, RIGHT

class Snake:
    def __init__(self):
        # 初始位置：屏幕中心
        self.reset()
        self.direction = RIGHT  # 初始方向
        self.grow = False  # 是否需要增长
    
    def reset(self):
        """重置蛇到初始状态"""
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        self.positions = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]
        self.length = 3
        self.direction = RIGHT
        self.grow = False
    
    def get_head_position(self):
        """获取蛇头位置"""
        return self.positions[0]
    
    def update(self):
        """更新蛇的位置"""
        head_x, head_y = self.get_head_position()
        dir_x, dir_y = self.direction
        
        # 计算新头部位置 (支持穿越边缘)
        new_x = (head_x + dir_x) % GRID_WIDTH
        new_y = (head_y + dir_y) % GRID_HEIGHT
        new_head = (new_x, new_y)
        
        # 检查自碰撞
        if new_head in self.positions[1:]:
            return False  # 碰撞
        
        # 更新位置
        self.positions.insert(0, new_head)
        
        # 处理增长
        if not self.grow:
            self.positions.pop()
        else:
            self.length += 1
            self.grow = False
            
        return True  # 无碰撞
    
    def change_direction(self, new_direction):
        """安全改变方向（禁止180度转向）"""
        # 禁止直接反向
        if (new_direction[0] * -1, new_direction[1] * -1) == self.direction:
            return
        
        self.direction = new_direction
    
    def grow_snake(self):
        """标记需要增长"""
        self.grow = True
    
    def draw(self, surface):
        """绘制蛇"""
        for i, position in enumerate(self.positions):
            x = position[0] * GRID_SIZE
            y = position[1] * GRID_SIZE
            
            # 蛇头特殊颜色
            color = (0, 255, 0) if i == 0 else (0, 200, 0)
            
            # 绘制蛇身矩形
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, (0, 100, 0), rect, 1)  # 边框