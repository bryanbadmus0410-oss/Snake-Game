import pygame
WINDOW_WIDTH=600
WINDOW_HEIGHT=600
SNAKE_SIZE=20
APPLE_SIZE=20
head_x = WINDOW_WIDTH//2
head_y = WINDOW_HEIGHT//2
snake_dx = 0
snake_dy = 0
FPS = 20 
clock = pygame.time.Clock()
from random import randint
body_coords = []
score = 0 

pygame.init()
eat = pygame.mixer.Sound("C:/Users/abadm/Documents/Coding/Snake Game/apple-eating-36127.mp3")

screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")

f = pygame.font.SysFont("arial",30)
score_text = f.render("SCORE : "+str(score),True,"red","blue")
score_rect = score_text.get_rect()
score_rect.topleft = (30,30)

gameover_text = f.render("GAMEOVER",True,"purple","yellow")
gameover_rect = gameover_text.get_rect()
gameover_rect.center = (300,300)

snakeposition=(head_x,head_y,SNAKE_SIZE,SNAKE_SIZE)
snake=pygame.draw.rect(screen,"green", snakeposition)

appleposition=(500,500,APPLE_SIZE,APPLE_SIZE)
apple=pygame.draw.rect(screen, "red", appleposition)
gameloop=True

while gameloop:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            gameloop=False


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                snake_dx= 0
                snake_dy = -10
            if event.key == pygame.K_s:
                snake_dx = 0
                snake_dy = 10
            if event.key == pygame.K_d:
                snake_dx = 10
                snake_dy = 0
            if event.key == pygame.K_a:
                snake_dx = -10
                snake_dy = 0 

    body_coords.insert(0,snakeposition)
    body_coords.pop()
    head_x = head_x + snake_dx
    head_y = head_y + snake_dy

    snakeposition=(head_x,head_y,SNAKE_SIZE,SNAKE_SIZE)

    if snake.colliderect(apple):
        eat.play()
        x = randint(50,WINDOW_WIDTH - 50)
        y = randint(50,WINDOW_HEIGHT - 50)
        appleposition=(x,y,APPLE_SIZE,APPLE_SIZE)
        body_coords.append(snakeposition)
        score = score + 1

    if snake.right>WINDOW_WIDTH or snake.left<0 or snake.top<0 or snake.bottom>WINDOW_HEIGHT or snakeposition in body_coords:
        screen.fill("pink")
        screen.blit(gameover_text,gameover_rect)
        pygame.display.update()
        pygame.time.delay(5000)
        gameloop = False


   

    screen.fill("blue")
    
    score_text = f.render("SCORE : "+str(score),True,"red","blue")
    screen.blit(score_text,score_rect)
    for part in body_coords:
        pygame.draw.rect(screen,"green", part)
    snake=pygame.draw.rect(screen,"green", snakeposition)

    
    apple=pygame.draw.rect(screen, "red", appleposition)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()