import pygame
import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# character setup
x = screen.get_width() / 5
y = screen.get_height() / 2
vy = 0
pos = pygame.Vector2(x, y)

# physics
jump_impulse = -2
gravity = 5

playing = False
running = True

# obstacles
obstacles = {}
obs_width = 60
obs_height = screen.get_height()

obs_gap = 80
obs_speed = -80
obs_spawn_delay = 3

def create_obstacle():
    obs_x = screen.get_width()
    obs_y = screen.get_height()/2 + 0.5*random.uniform(-screen.get_height()/2, screen.get_height()/2)

    obs = pygame.Vector2(obs_x, obs_y)
    obstacles[str(len(obstacles))] = obs

    print("Made an obstacle at", obs_x, obs_y)

# world
elapsed_time = 0
last_obstacle = -999

def reset():
    print("reset")
    global x 
    global y 
    global vy
    global pos
    global last_obstacle

    x = screen.get_width() / 5
    y = screen.get_height() / 2
    pos = pygame.Vector2(x, y)

    vy = 0

    last_obstacle = -999
    obstacles.clear()

reset()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not playing:
                    playing = True
                else:
                    vy = jump_impulse
    
    # clear previous frame
    screen.fill("deepskyblue")

    # main
    y += vy
    pos = pygame.Vector2(x, y)

    pygame.draw.circle(screen, "yellow", pos, 10)

    if playing:
        vy += gravity * dt

        if elapsed_time - last_obstacle > obs_spawn_delay:
            create_obstacle()
            last_obstacle = elapsed_time
        
        for obs_key in obstacles:
            obs = obstacles[obs_key]
            
            #render
            rect_top = pygame.Rect(0, 0, obs_width, obs_height)
            rect_top.center = (obs.x, obs.y - obs_height/2 - obs_gap/2)
            rect_bottom = pygame.Rect(0, 0, obs_width, obs_height)
            rect_bottom.center = (obs.x, obs.y + obs_height/2 + obs_gap/2)
            pygame.draw.rect(screen, "green", rect_top)
            pygame.draw.rect(screen, "green", rect_bottom)

            #collider
            if abs(obs.x - x) <= obs_width/2 and abs(obs.y - y) >= obs_gap/2:
                playing = False
                reset()
                break

            #move
            obstacles[obs_key] += pygame.Vector2(obs_speed * dt, 0)
        
        if abs(screen.get_height()/2 - y) >= screen.get_height()/2:
            playing = False
            reset()

    pygame.display.flip()

    dt = clock.tick(60) / 1000
    elapsed_time += dt

pygame.quit()