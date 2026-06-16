"""
Flappy bird
by Shayaan
import pygame
Install pygame: python -m pip install pygame --ce
Run: python flappybird.py
Controls: Space/Page Up = flap, R = restart, ESC = quit
"""  
W = 480
H = 720
FPS = 60
GRAVITY = 0.5
FLAP = -9
PIPE_W = 80
PIPE_H = 500
SPAWN_MS = 1500
PIPE_GAP = 200
PIPE_SPEED = 3
GROUND_H = 100
GROUND_W = 40
BIRD_X = 100
BIRD_R = 20
    for p in pipes:
        pygame.draw.rect(screen, (0, 170, 0), (p[0] - 5, 0, PIPE_W + 10, p[1] - PIPE_GAP // 2 + 5))
        pygame.draw.rect(screen, (0, 170, 0), (p[0] - 5, p[1] + PIPE_GAP // 2, PIPE_W + 10, H - 5 - (p[1] + PIPE_GAP // 2)))
        pygame.draw.rect(screen, (0, 170, 0), (p[0] - 5, p[1] - PIPE_GAP // 2 + 5, PIPE_W + 10, PIPE_GAP - 10))

    for c in clouds:
        pygame.draw.circle(screen, (255, 255, 255), c, 20)
        pygame.draw.circle(screen, (255, 255, 255), (c[0] + 15, c[1] + 10), 25)
        pygame.draw.circle(screen, (255, 255, 255), (c[0] - 15, c[1] + 10), 25)

    for g in grounds:
        pygame.draw.rect(screen, (200, 200, 200), (g, H - GROUND_H, 40, GROUND_H))
        pygame.draw.rect(screen, (170, 170, 170), (g + 20, H - GROUND_H, 40, GROUND_H))
        pygame.draw.rect(screen, (0, 0, 0), (g + 40, H - GROUND_H, 40, GROUND_H))

    for b in buildings:
        pygame.draw.rect(screen, (170, 170, 170), (b, H - GROUND_H - 150, 40, 150))
        pygame.draw.rect(screen, (200, 200, 200), (b + 20, H - GROUND_H - 200, 40, 200))

    # --- Draw bird ---
    pygame.draw.circle(screen, (255, 220, 0), (BIRD_X + 1, int(bird[0] - 1)), BIRD_R)
    pygame.draw.circle(screen, (255, 140, 0), (BIRD_X + 1, int(bird[0] - 1)), BIRD_R, 3)
    # --- Eye ---
    pygame.draw.circle(screen, (255, 255, 255), (BIRD_X + 8, int(bird[0]) - 5), 5)
    pygame.draw.circle(screen, (0, 0, 0), (BIRD_X + 9, int(bird[0]) - 5), 2)
    # --- Beak ---
    s = pygame.Surface((36, 18), pygame.SRCALPHA)
    cx, cy = 0, 8
    pygame.draw.polygon(s, (255, 140, 0), [(cx + 12, cy - 2), (cx + 24, cy + 1), (cx + 12, cy + 6)])
    # Rotations
    rot = pygame.transform.rotate(s, -bird[2])
    screen.blit(rot, rot.get_rect(center=(BIRD_X + 1, int(bird[0] - 1))))

    # state: "start", "play", "over"
    if state == "start":
        bird[0] = H // 2 + int(pygame.math.Vector2(1, 0).rotate(t * 4).x)
    elif state == "play":
        bird[1] += GRAVITY
        bird[0] += bird[1]
        bird[2] = min(max(-90, bird[1] * bird[1] * 3), 25)
        buildings = [b - PIPE_SPEED for b in buildings if b > -40]
        grounds = [g - PIPE_SPEED for g in grounds if g > -40]
    if state == "over":
        bird[1] += GRAVITY
        bird[0] += bird[1]
        bird[2] = min(max(-90, bird[1] * bird[1] * 3), 25)
        buildings = [b - PIPE_SPEED for b in buildings if b > -40]
        grounds = [g - PIPE_SPEED for g in grounds if g > -40]
        pipes = [p for p in pipes if p[0] > -PIPE_W]
        if len(pipes) == 0 and len(buildings) == 0 and len(grounds) == 0:
            state = "start"
    if state == "over":
        bird[1] += GRAVITY
        bird[0] += bird[1]
        bird[2] = min(max(-90, bird[1] * bird[1] * 3), 25)
        buildings = [b - PIPE_SPEED for b in buildings if b > -40]
        grounds = [g - PIPE_SPEED for g in grounds if g > -40]
        pipes = [p for p in pipes if p[0] > -PIPE_W]
        if len(pipes) == 0 and len(buildings) == 0 and len(grounds) == 0:
            state = "start"
import pygame
import random
pygame.init()
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
state = "start"
bird = [H // 2, 0, 0]
pipes = []
buildings = []
grounds = []
clouds = []
spawn_timer = 0
running = True
t = 0
    "for" event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False
        if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_ESCAPE:
        running = False
    if event.key in (pygame.K_SPACE, pygame.K_UP):
        if state == "start":
            state = "play"
        elif state == "play":
            bird[1] = FLAP
        elif state == "over":
            state = "start"
            bird = [H // 2, 0, 0]
            pipes = []
            buildings = []
            grounds = []
            clouds = []
                                screen.fill((135, 206, 235))
                                if state == "play":
                                    spawn_timer += clock.get_time()
                                    if spawn_timer > SPAWN_MS:
                                        spawn_timer = 0
                                        pipe = [W, random.randint(PIPE_GAP // 2 + 20, H - GROUND_H - PIPE_GAP // 2 - 20 - 5)]
                                        pipes.append(pipe)
                                        buildings.append(W)
                                        grounds.append(W)
                                        clouds.append([W, random.randint(50, H - GROUND_H - 200)])
                                        
                                        font = pygame.font.SysFont("Press Start 2P", 480)
                                        text = font.render(str(score), True, (255, 255, 255))
                                        screen.blit(text, text.get_rect(center=(W // 2, H // 2 - 100)))
                                        text = font.render(str(score), True, (255, 255, 255))
                                        score += 1
                                        font_big = pygame.font.SysFont("Press Start 2P", 48)
                                        text_big = font_big.render("Game Over", True, (255, 255, 255))
                                        screen.blit(text_big, text_big.get_rect(center=(W // 2, H // 2)))
                                        font_small = pygame.font.SysFont("Press Start 2P", 24)
                                        text_small = font_small.render("Press R to Restart", True, (255, 255, 255))
                                        screen.blit(text_small, text_small.get_rect(center=(W // 2, H // 2 + 50)))
                                        font_medium = pygame.font.SysFont("Press Start 2P", 36)
                                        text_medium = font_medium.render("Score: " + str(score), True, (255, 255, 255))
                                        screen.blit(text_medium, text_medium.get_rect(center=(W // 2, H // 2 + 100)))

                                        if state == "start":
                                            score = 0
                                            screen.fill((135, 206, 235))
                                            text = font_big.render("Flap.py", True, (255, 255, 255))
                                            screen.blit(text, text.get_rect(center=(W // 2, H // 2 - 100)))
                                            text = font_small.render("Press Space to Start", True, (255, 255, 255))
                                            screen.blit(text, text.get_rect(center=(W // 2, H // 2)))
                                            text = font_medium.render("By MoShay", True, (255, 255, 255))
                                            screen.blit(text, text.get_rect(center=(W // 2, H // 2 + 50)))
                                        if state == "over":
                                            font_big = pygame.font.SysFont("Press Start 2P", 48)
                                            text_big = font_big.render("Game Over", True, (255, 255, 255))
                                            screen.blit(text_big, text_big.get_rect(center=(W // 2, H // 2)))
                                            font_small = pygame.font.SysFont("Press Start 2P", 24)
                                            text_small = font_small.render("Press R to Restart", True, (255, 255, 255))
                                            screen.blit(text_small, text_small.get_rect(center = (W // 2 , H // 2 + 50)))
                                            font_medium = pygame.font.SysFont("Press Start 2P", 36)
                                            text_medium = font_medium.render("Score : " + str(score), True, (255, 255, 255))
                                            screen.blit(text_medium, text_medium.get_rect(center=(W // 2, H // 2 + 100)))
                                            clock.tick(FPS)
                                        
                                        