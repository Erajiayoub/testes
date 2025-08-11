import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Game variables
clock = pygame.time.Clock()
FPS = 10

class Snake:
    def __init__(self):
        self.body = [[100, 50], [90, 50], [80, 50]]
        self.direction = "RIGHT"

    def move(self):
        head = self.body[0].copy()
        if self.direction == "RIGHT":
            head[0] += 10
        elif self.direction == "LEFT":
            head[0] -= 10
        elif self.direction == "UP":
            head[1] -= 10
        elif self.direction == "DOWN":
            head[1] += 10

        self.body.insert(0, head)
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1].copy())

    def draw(self, surface):
        for segment in self.body:
            pygame.draw.rect(surface, GREEN, pygame.Rect(segment[0], segment[1], 10, 10))

class Food:
    def __init__(self):
        self.position = [random.randrange(1, (WIDTH//10)) * 10, random.randrange(1, (HEIGHT//10)) * 10]
        self.is_eaten = False

    def spawn(self):
        if self.is_eaten:
            self.position = [random.randrange(1, (WIDTH//10)) * 10, random.randrange(1, (HEIGHT//10)) * 10]
            self.is_eaten = False

    def draw(self, surface):
        pygame.draw.rect(surface, RED, pygame.Rect(self.position[0], self.position[1], 10, 10))

def game_over():
    font = pygame.font.SysFont('arial', 60)
    text = font.render("Game Over", True, WHITE)
    text_rect = text.get_rect(center=(WIDTH/2, HEIGHT/2))
    SCREEN.blit(text, text_rect)
    pygame.display.flip()
    pygame.time.wait(2000)
    pygame.quit()
    sys.exit()

def main():
    """Main game loop"""
    snake = Snake()
    food = Food()
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake.direction != "DOWN":
                    snake.direction = "UP"
                elif event.key == pygame.K_DOWN and snake.direction != "UP":
                    snake.direction = "DOWN"
                elif event.key == pygame.K_LEFT and snake.direction != "RIGHT":
                    snake.direction = "LEFT"
                elif event.key == pygame.K_RIGHT and snake.direction != "LEFT":
                    snake.direction = "RIGHT"

        snake.move()

        if snake.body[0] == food.position:
            snake.grow()
            food.is_eaten = True
            score += 1

        food.spawn()

        # Collision with walls
        if snake.body[0][0] >= WIDTH or snake.body[0][0] < 0 or snake.body[0][1] >= HEIGHT or snake.body[0][1] < 0:
            game_over()

        # Collision with self
        for segment in snake.body[1:]:
            if snake.body[0] == segment:
                game_over()

        SCREEN.fill(BLACK)
        snake.draw(SCREEN)
        food.draw(SCREEN)

        # Display score
        font = pygame.font.SysFont('arial', 20)
        score_text = font.render(f"Score: {score}", True, WHITE)
        SCREEN.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    main()
