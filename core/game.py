# core/game.py
import pygame
import sys
from .snake import Snake
from .food import Food
from utils.config import *

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('贪吃蛇 - Python实战项目')
        
        # 设置字体
        self.font = pygame.font.SysFont('SimHei', 24)  # 支持中文
        self.small_font = pygame.font.SysFont('SimHei', 18)
        
        # 创建窗口
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.surface = pygame.Surface(self.screen.get_size())
        self.surface = self.surface.convert()
        
        # 初始化游戏对象
        self.reset_game()
    
    def reset_game(self):
        """重置游戏状态"""
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.paused = False
        self.speed = FPS
        self.foods_eaten = 0
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                
                # 游戏结束时按空格重玩
                if self.game_over and event.key == pygame.K_SPACE:
                    self.reset_game()
                
                # 暂停/继续
                if event.key == pygame.K_p:
                    self.paused = not self.paused
                
                # 方向控制（游戏进行中且未暂停）
                if not self.game_over and not self.paused:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(RIGHT)
    
    def check_collision(self):
        """检查碰撞"""
        # 检查是否吃到食物
        if self.snake.get_head_position() == self.food.position:
            self.snake.grow_snake()
            self.score += 10
            self.foods_eaten += 1
            self.food.randomize_position()
            
            # 避免食物生成在蛇身上
            while self.food.position in self.snake.positions:
                self.food.randomize_position()
            
            # 每5个食物加速
            if self.foods_eaten % 5 == 0 and self.speed < MAX_SPEED:
                self.speed += SPEED_INCREMENT
    
    def draw_grid(self):
        """绘制背景网格"""
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            for x in range(0, SCREEN_WIDTH, GRID_SIZE):
                rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
                # 棋盘格效果
                color = (30, 30, 30) if (x // GRID_SIZE + y // GRID_SIZE) % 2 == 0 else (40, 40, 40)
                pygame.draw.rect(self.surface, color, rect)
    
    def draw_info_panel(self):
        """绘制信息面板"""
        # 顶部信息栏
        info_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 30)
        pygame.draw.rect(self.surface, BLUE, info_rect)
        
        # 分数
        score_text = self.font.render(f'分数: {self.score}', True, WHITE)
        self.surface.blit(score_text, (10, 5))
        
        # 速度
        speed_text = self.small_font.render(f'速度: {self.speed}', True, WHITE)
        self.surface.blit(speed_text, (150, 8))
        
        # 控制提示
        if self.game_over:
            controls = "按 [SPACE] 重新开始"
        elif self.paused:
            controls = "已暂停 - 按 [P] 继续"
        else:
            controls = "移动: WASD/方向键 | 暂停: P | 退出: ESC"
        
        controls_text = self.small_font.render(controls, True, WHITE)
        text_rect = controls_text.get_rect(center=(SCREEN_WIDTH//2, 15))
        self.surface.blit(controls_text, text_rect)
    
    def draw_game_over(self):
        """绘制游戏结束画面"""
        if not self.game_over:
            return
        
        # 半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))  # 黑色半透明
        self.surface.blit(overlay, (0, 0))
        
        # 游戏结束文本
        game_over_text = self.font.render('游戏结束!', True, RED)
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 40))
        self.surface.blit(game_over_text, text_rect)
        
        # 分数
        score_text = self.font.render(f'最终分数: {self.score}', True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        self.surface.blit(score_text, score_rect)
        
        # 提示
        restart_text = self.small_font.render('按 [SPACE] 重新开始 或 [ESC] 退出', True, GRAY)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40))
        self.surface.blit(restart_text, restart_rect)
    
    def update(self):
        """更新游戏状态"""
        if self.game_over or self.paused:
            return
        
        # 更新蛇位置
        if not self.snake.update():
            self.game_over = True
        
        # 检查碰撞
        self.check_collision()
    
    def draw(self):
        """绘制游戏"""
        self.draw_grid()
        self.snake.draw(self.surface)
        self.food.draw(self.surface)
        self.draw_info_panel()
        self.draw_game_over()
        
        # 将绘制内容复制到屏幕
        self.screen.blit(self.surface, (0, 0))
        pygame.display.flip()
    
    def run(self):
        """游戏主循环"""
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.speed)