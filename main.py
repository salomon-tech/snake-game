#simple snake game in python with Pygame and random

# import
import pygame
import random

pygame.init()
window = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()

snake = [(200, 200)]
snake_dir = (0, 0)
food_snake = pygame.rect(random.randrange(0, 380, 20), random.randrange(0, 380, 20), 28, 20)
score = 0
font = pygame.font.Font(None, 36)

def reset_game():
  global snake, snake_dir, food_snake, score
  snake = [(200, 200)]
  snake_dir = (0, 0)
  food_snake = (random.randrange(0, 380, 20), random.randrange(0, 380, 20))
  score = 0

running_game = True
while running_game:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running_game = False

  keys = pygame.key.get_pressed()
  if keys[pygame.K_UP] and snake_dir != (0, 20):
    snake_dir = (0, -20)
  elif keys[pygame.K_DOWN] and snake_dir != (0, -20):
    snake_dir = (0, 20)
  elif keys[pygame.K_LEFT] and snake_dir != (20, 0):
    snake_dir = (-20, 0)
  elif keys[pygame.K_RIGHT] and snake != (-20, 0):
    snake_dir = (20, 0)

  if snake_dir != (0, 0):
    head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
    snake.insert(0, head)

    if pygame.Rect(head, (20, 20)).collidedict(food_snake):
      score += 1
      food_snake.topleft = (random.randrange(0, 380, 20), random.randrange(0, 380, 20))
    else:
      snake.pop()
    if (head in snake[1:] or head[0] < 0 or head[0] >= 400 or head[1] < 0 or head[1] >= 400):
      reset_game()

  window.fill((0, 0, 0))
  for position in snake:
    pygame.draw.rect(window, (0, 255, 0), (position[0], position[1], 20, 20))
    pygame.draw.rect(window, (255, 0, 0), food_snake)
    score_text = font.render(f"Score: {score} ", True, (255, 255, 255))
    window.blit(score_text, (10, 10))
    pygame.display.flip()
    clock.tick(15)