from pico2d import *
import random

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass

class Boy:
    def __init__(self):
        self.x = random.randint(100, 700)
        self.image = load_image('run_animation.png')
        self.frame = random.randint(0, 7)

    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)

    def update(self):
        self.x += 5
        self.frame = random.randint(0, 7)
    pass

class Ball():
    def __init__(self, image_file):
        self.x = random.randint(30, 770)
        self.y = 599
        self.speed = random.randint(5, 20)
        self.image = load_image(image_file)

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.y = max(70, self.y - self.speed)

def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    global running
    running = True

    global world
    world = []

    grass = Grass()
    world.append(grass)

    team = [Boy() for _ in range(11)]
    world += team

    Big_ball = [Ball('ball41x41.png') for _ in range(10)]
    world += Big_ball

    Small_ball = [Ball('ball21x21.png') for _ in range(10)]
    world += Small_ball
    pass

def update_world():
    for game_object in world:
        game_object.update()
    pass

def render_world():
    clear_canvas()

    for game_object in world:
        game_object.draw()

    update_canvas()
    pass

open_canvas()
reset_world()

while running:
    handle_events()

    update_world()

    render_world()
    delay(0.05)


close_canvas()
