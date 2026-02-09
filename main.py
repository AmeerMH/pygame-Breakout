import pygame
import random

pygame.init()

# =====================
# SCREEN
# =====================
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout")

clock = pygame.time.Clock()

# =====================
# COLORS
# =====================
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE  = (50, 100, 255)
RED   = (220, 50, 50)
GRAY  = (200, 200, 200)

# =====================
# PADDLE
# =====================
paddle_width = 120
paddle_height = 15
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 40
paddle_speed = 8

# =====================
# BALL
# =====================
ball_radius = 10
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_dx = 5
ball_dy = -5

# =====================
# BRICKS
# =====================
brick_rows = 5
brick_cols = 10
brick_width = WIDTH // brick_cols
brick_height = 30

bricks = []
for row in range(brick_rows):
    for col in range(brick_cols):
        brick = pygame.Rect(
            col * brick_width + 5,
            row * brick_height + 40,
            brick_width - 10,
            brick_height - 10
        )
        bricks.append(brick)

# =====================
# GAME LOOP
# =====================
running = True
while running:
    clock.tick(60)
    screen.fill(BLACK)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # =====================
    # INPUT
    # =====================
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle_x > 0:
        paddle_x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle_x + paddle_width < WIDTH:
        paddle_x += paddle_speed

    paddle = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)

    # =====================
    # MOVE BALL
    # =====================
    ball_x += ball_dx
    ball_y += ball_dy

    # WALL COLLISION
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        ball_dx *= -1
    if ball_y - ball_radius <= 0:
        ball_dy *= -1

    # GAME OVER
    if ball_y > HEIGHT:
        running = False

    ball_rect = pygame.Rect(
        ball_x - ball_radius,
        ball_y - ball_radius,
        ball_radius * 2,
        ball_radius * 2
    )

    # PADDLE COLLISION
    if ball_rect.colliderect(paddle):
        ball_dy *= -1

    # BRICK COLLISION
    for brick in bricks[:]:
        if ball_rect.colliderect(brick):
            bricks.remove(brick)
            ball_dy *= -1
            break

    # =====================
    # DRAW
    # =====================
    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.circle(screen, WHITE, (ball_x, ball_y), ball_radius)

    for brick in bricks:
        pygame.draw.rect(screen, RED, brick)

    pygame.display.update()

pygame.quit()
