import math
import pygame

pygame.init()

# إعدادات النافذة
WIDTH, HEIGHT = 900, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Heart Love You - Pygame")
clock = pygame.time.Clock()

# الألوان
BG_COLOR = (10, 10, 18)        # خلفية داكنة قريبة للأسود
HEART_COLOR = (255, 70, 155)    # لون وردي/فوشي

# خط النص
font = pygame.font.SysFont("arial", 16, bold=True)
text_surface = font.render("LOVE YOU", True, HEART_COLOR)

def heart_points(num_points=360, scale=19):
    points = []
    cx, cy = WIDTH // 2, HEIGHT // 2 - 20
    for i in range(num_points):
        t = (2 * math.pi * i) / num_points
        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        px = cx + x * scale
        py = cy + y * scale
        points.append((px, py))
    return points

pts = heart_points(num_points=360, scale=19)
index = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)

    current_count = min(index, len(pts))
    for i in range(current_count):
        px, py = pts[i]
        rect = text_surface.get_rect(center=(px, py))
        screen.blit(text_surface, rect)

    if index < len(pts):
        index += 4

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
      
