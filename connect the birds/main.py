import os
os.environ['SDL_VIDEO_WINDOW_POS'] = f"{100},{100}"

import random
import pgzrun

WIDTH = 1000
HEIGHT = 700

def draw():
    screen.blit('background', (0, 0) )


pgzrun.go()