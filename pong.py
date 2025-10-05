import pygame, sys, random

def point_won(winner):
    global opponent_points, player_points

    if winner == 'opponent':
        opponent_points += 1
    if winner == 'player':
        player_points += 1

    

def ball_animation():
    global ball_speed_x, ball_speed_y
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >+ screen_height:
        ball_speed_y *= -1
    if ball.left <= 0:
        ball_restart()
        point_won('player')
    if ball.right >= screen_width:
        ball_restart()
        point_won('opponent')

    if ball.colliderect(player) or ball.colliderect(opponent):
        ball_speed_x *= -ball_speed_increase
        hit_sound.play()

def player_animation():
    player.y += player_speed
    if player.top <= 0:
        player.top = 0
    if player.bottom >= screen_height:
        player.bottom = screen_height

def opponent_animation():
    if opponent.top < ball.y:
        opponent.top += opponent_speed
    if opponent.bottom > ball.y:
        opponent.bottom -= opponent_speed

    if opponent.top <= 35:
        opponent.top = 35
    if opponent.bottom >= screen_height:
        opponent.bottom = screen_height

def ball_restart():
    global ball_speed_x, ball_speed_y
    ball.center = (screen_width/2, screen_height/2)
    ball_speed_x = ball_start_speed * random.choice((1, -1))
    ball_speed_y = ball_start_speed * random.choice((1, -1))

#General Setup
pygame.init()
clock = pygame.time.Clock()

#Music and Sounds
bootup_sound = pygame.mixer.Sound('video-game-bonus.mp3')

bootup_sound.play()

hit_sound = pygame.mixer.Sound('bubble-sound.mp3')
pygame.mixer.music.set_volume(0.8)

pygame.mixer.music.load('background-music.mp3')
pygame.mixer.music.set_volume(0.05)
pygame.mixer.music.play(-1, 0.0)


#Setting up the window

# screen_width = 1280
# screen_height = 960
screen_width = 960
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong')

#Game Rectangles
ball = pygame.Rect(screen_width/2 -15,screen_height/2 -15,30,30)
player = pygame.Rect(screen_width -20,screen_height/2 -70,10,140)
opponent = pygame.Rect(10,screen_height/2 -70,10,140)

bg_color = pygame.Color('grey12')
light_grey = (200,200,200)

ball_start_speed = 7
ball_speed_increase = 1.02
ball_speed_x = ball_start_speed * random.choice((1, -1))
ball_speed_y = ball_start_speed * random.choice((1, -1))
player_speed = 0
opponent_speed = 9



opponent_points, player_points = 0, 0

score_font = pygame.font.Font(None, 100) 

while True:
    #Handling input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                player_speed += 7
            if event.key == pygame.K_UP:
                player_speed -= 7
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                player_speed -= 7
            if event.key == pygame.K_UP:
                player_speed += 7
        
    ball_animation()
    player_animation()
    opponent_animation()


    

#visuals
    screen.fill(bg_color)
    pygame.draw.rect(screen,light_grey,player)
    pygame.draw.rect(screen,light_grey,opponent)
    pygame.draw.ellipse(screen,light_grey,ball)
    pygame.draw.aaline(screen,light_grey, (screen_width/2,0),(screen_width/2,screen_height))

    opponent_score_display = score_font.render(str(opponent_points), True, 'white' )
    player_score_display = score_font.render(str(player_points), True, 'white' )
    screen.blit(opponent_score_display,(screen_width/4,20))
    screen.blit(player_score_display,(3*screen_width/4,20))
#Updating the game window
    pygame.display.flip()
    clock.tick(60)
