import pygame
import numpy as np
import cv2
import random
import sys

WIDTH, HEIGHT = 600, 400
GRID_SIZE = 20
FPS = 60 
MOVE_DELAY = 150 

COLOR_BLACK = (20, 20, 20)
COLOR_WHITE = (255, 255, 255)
COLOR_SNAKE = (50, 205, 50)
COLOR_FOOD = (255, 69, 0)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Game: Pygame + NumPy + OpenCV")
        self.clock = pygame.time.Clock()
        
        self.last_move_time = 0
        self.reset_game()
        self.show_menu()

    def reset_game(self):
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = pygame.K_RIGHT
        self.next_direction = pygame.K_RIGHT
        self.score = 0
        self.spawn_food()

    def spawn_food(self):
        while True:
            self.food = (random.randint(0, (WIDTH - GRID_SIZE) // GRID_SIZE) * GRID_SIZE,
                         random.randint(0, (HEIGHT - GRID_SIZE) // GRID_SIZE) * GRID_SIZE)
            if self.food not in self.snake:
                break

    def show_menu(self):
        """Sử dụng OpenCV và NumPy để dựng màn hình Start Menu chính căn giữa tuyệt đối"""
        canvas = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        
        msg_title = "Snake Game"
        msg1 = "Press SPACE to Start Game"
        msg2 = "Press Q to Quit"
        
        text_w_title = cv2.getTextSize(msg_title, font, 1.0, 2)[0][0]
        x_title = (WIDTH - text_w_title) // 2
        
        text_w_msg1 = cv2.getTextSize(msg1, font, 0.8, 2)[0][0]
        x_msg1 = (WIDTH - text_w_msg1) // 2
        
        text_w_msg2 = cv2.getTextSize(msg2, font, 0.7, 1)[0][0]
        x_msg2 = (WIDTH - text_w_msg2) // 2

        cv2.putText(canvas, msg_title, (x_title, HEIGHT // 4), font, 1.0, (0, 255, 127), 2)
        cv2.putText(canvas, msg1, (x_msg1, HEIGHT // 2 + 40), font, 0.8, (255, 255, 255), 2)
        cv2.putText(canvas, msg2, (x_msg2, HEIGHT // 2 + 90), font, 0.7, (0, 0, 255), 1)

        canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)

        overlay = pygame.surfarray.make_surface(np.transpose(canvas, (1, 0, 2)))

        waiting = True
        while waiting:
            self.screen.blit(overlay, (0, 0))
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                        waiting = False  
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
            self.clock.tick(FPS)
    def show_game_over(self):
        """Sử dụng OpenCV và NumPy để tạo màn hình Game Over"""
        canvas = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        
        msg1 = f"GAME OVER! Score: {self.score}"
        msg2 = "Press R to Restart or Q to Quit"
        
        cv2.putText(canvas, msg1, (WIDTH // 6, HEIGHT // 2), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.putText(canvas, msg2, (WIDTH // 8, HEIGHT // 2 + 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)

        canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)
        overlay = pygame.surfarray.make_surface(np.transpose(canvas, (1, 0, 2)))
        
        waiting = True
        while waiting:
            self.screen.blit(overlay, (0, 0))
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
                        waiting = False
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
            self.clock.tick(FPS)
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and self.direction != pygame.K_DOWN:
                        self.next_direction = pygame.K_UP
                    elif event.key == pygame.K_DOWN and self.direction != pygame.K_UP:
                        self.next_direction = pygame.K_DOWN
                    elif event.key == pygame.K_LEFT and self.direction != pygame.K_RIGHT:
                        self.next_direction = pygame.K_LEFT
                    elif event.key == pygame.K_RIGHT and self.direction != pygame.K_LEFT:
                        self.next_direction = pygame.K_RIGHT

            current_time = pygame.time.get_ticks()
            if current_time - self.last_move_time > MOVE_DELAY:
                self.direction = self.next_direction
                head_x, head_y = self.snake[0]

                if self.direction == pygame.K_UP: head_y -= GRID_SIZE
                elif self.direction == pygame.K_DOWN: head_y += GRID_SIZE
                elif self.direction == pygame.K_LEFT: head_x -= GRID_SIZE
                elif self.direction == pygame.K_RIGHT: head_x += GRID_SIZE

                new_head = (head_x, head_y)

                if (head_x < 0 or head_x >= WIDTH or 
                    head_y < 0 or head_y >= HEIGHT or 
                    new_head in self.snake):
                    self.show_game_over()
                    self.last_move_time = pygame.time.get_ticks()
                    continue

                self.snake.insert(0, new_head)
                if new_head == self.food:
                    self.score += 1
                    self.spawn_food()
                else:
                    self.snake.pop()
                self.last_move_time = current_time

            self.screen.fill(COLOR_BLACK)
            pygame.draw.rect(self.screen, COLOR_FOOD, (self.food[0], self.food[1], GRID_SIZE-1, GRID_SIZE-1))

            for i, segment in enumerate(self.snake):
                color = (0, 255, 127) if i == 0 else COLOR_SNAKE
                pygame.draw.rect(self.screen, color, (segment[0], segment[1], GRID_SIZE-1, GRID_SIZE-1))

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
