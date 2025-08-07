import pygame
import sys
import random

# --- Configurações Globais ---
WIDTH, HEIGHT = 480, 320
FPS = 60

# --- Cores ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# --- Classes ---
class Player:
    def __init__(self):
        self.size = 20
        self.speed = 5
        self.rect = pygame.Rect(
            WIDTH // 2 - self.size // 2,
            HEIGHT - self.size - 10,
            self.size,
            self.size
        )

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x = max(self.rect.x - self.speed, 0)
        if keys[pygame.K_RIGHT]:
            self.rect.x = min(self.rect.x + self.speed, WIDTH - self.size)

    def draw(self, surf):
        pygame.draw.rect(surf, WHITE, self.rect)

class Bullet:
    def __init__(self, x, y):
        self.size = 5
        self.speed = 7
        self.rect = pygame.Rect(x, y, self.size, self.size)

    def update(self):
        self.rect.y -= self.speed

    def draw(self, surf):
        pygame.draw.rect(surf, RED, self.rect)

    def off_screen(self):
        return self.rect.y < 0

class Enemy:
    def __init__(self):
        self.size = 20
        self.speed = 3
        self.direction = 1
        self.rect = pygame.Rect(
            random.randint(0, WIDTH - self.size),
            50,
            self.size,
            self.size
        )

    def update(self):
        self.rect.x += self.speed * self.direction
        if self.rect.x <= 0 or self.rect.x >= WIDTH - self.size:
            self.direction *= -1

    def reset(self):
        self.rect.x = random.randint(0, WIDTH - self.size)
        self.rect.y = 50

    def draw(self, surf):
        pygame.draw.rect(surf, WHITE, self.rect)

# --- Inicialização ---
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pixel Shooter")
clock = pygame.time.Clock()

player = Player()
enemy = Enemy()
bullet = None

# --- Loop Principal ---
def main():
    global bullet
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        player.move(keys)

        # Atirar (só um tiro na tela)
        if keys[pygame.K_SPACE] and bullet is None:
            bullet_x = player.rect.centerx - 2
            bullet_y = player.rect.top - 5
            bullet = Bullet(bullet_x, bullet_y)

        # Atualização do tiro
        if bullet:
            bullet.update()
            if bullet.off_screen():
                bullet = None

        # Atualização do inimigo
        enemy.update()

        # Colisão tiro/inimigo
        if bullet and enemy.rect.colliderect(bullet.rect):
            bullet = None
            enemy.reset()

        # --- Desenhar ---
        screen.fill(BLACK)
        player.draw(screen)
        enemy.draw(screen)
        if bullet:
            bullet.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()