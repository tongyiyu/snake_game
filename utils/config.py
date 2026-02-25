# utils/config.py
"""游戏配置参数"""

# 屏幕设置
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20  # 网格大小
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# 颜色定义 (R,G,B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 100, 255)
GRAY = (50, 50, 50)

# 游戏设置
FPS = 10  # 初始速度
SPEED_INCREMENT = 1  # 每5个食物加速1
MAX_SPEED = 25  # 最大速度

# 方向常量
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)