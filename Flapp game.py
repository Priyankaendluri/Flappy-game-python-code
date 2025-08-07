import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 400, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Game variables
FPS = 60
GRAVITY = 0.5
BIRD_JUMP = -10
PIPE_GAP = 150
PIPE_WIDTH = 70
PIPE_SPEED = 3

font = pygame.font.SysFont(None, 40)

# Bird class
class Bird:
    def __init__(self):
        self.x = 50
        self.y = HEIGHT // 2
        self.velocity = 0
        self.width = 30
        self.height = 30
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        self.rect.topleft = (self.x, self.y)

    def jump(self):
        self.velocity = BIRD_JUMP

    def draw(self):
        pygame.draw.rect(SCREEN, BLUE, self.rect)

# Pipe class
class Pipe:
    def __init__(self):
        self.x = WIDTH
        self.height = random.randint(50, HEIGHT - PIPE_GAP - 50)
        self.top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        self.bottom_rect = pygame.Rect(self.x, self.height + PIPE_GAP, PIPE_WIDTH, HEIGHT - self.height - PIPE_GAP)

    def update(self):
        self.x -= PIPE_SPEED
        self.top_rect.x = self.x
        self.bottom_rect.x = self.x

    def draw(self):
        pygame.draw.rect(SCREEN, GREEN, self.top_rect)
        pygame.draw.rect(SCREEN, GREEN, self.bottom_rect)

    def off_screen(self):
        return self.x + PIPE_WIDTH < 0

    def collide(self, bird):
        return self.top_rect.colliderect(bird.rect) or self.bottom_rect.colliderect(bird.rect)

def draw_text(text, x, y):
    img = font.render(text, True, BLACK)
    SCREEN.blit(img, (x, y))

def main():
    clock = pygame.time.Clock()
    bird = Bird()
    pipes = []
    score = 0
    running = True
    spawn_pipe_event = pygame.USEREVENT + 1
    pygame.time.set_timer(spawn_pipe_event, 1500)  # spawn pipe every 1.5 sec

    while running:
        clock.tick(FPS)
        SCREEN.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()
            if event.type == spawn_pipe_event:
                pipes.append(Pipe())

        bird.update()
        bird.draw()

        remove_pipes = []
        for pipe in pipes:
            pipe.update()
            pipe.draw()

            if pipe.collide(bird):
                running = False  # Game over

            if pipe.x + PIPE_WIDTH < bird.x and not hasattr(pipe, 'passed'):
                score += 1
                pipe.passed = True  # Mark pipe as passed to avoid multiple score increments

            if pipe.off_screen():
                remove_pipes.append(pipe)

        for pipe in remove_pipes:
            pipes.remove(pipe)

        # Check if bird hits top or bottom
        if bird.y <= 0 or bird.y + bird.height >= HEIGHT:
            running = False

        draw_text(f"Score: {score}", 10, 10)

        pygame.display.update()

    # Game Over message
    SCREEN.fill(WHITE)
    draw_text("Game Over!", WIDTH // 2 - 80, HEIGHT // 2 - 30)
    draw_text(f"Score: {score}", WIDTH // 2 - 50, HEIGHT // 2 + 10)
    pygame.display.update()
    pygame.time.wait(3000)

if __name__ == "__main__":
    main()

