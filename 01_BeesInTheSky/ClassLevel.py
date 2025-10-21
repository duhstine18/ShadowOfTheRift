import pygame
from Config import *
from ClassBackground import Background
class Level():
    def __init__(self ,displaySurface):

        self.skyImage = pygame.image.load(SPRITESHEET_PATH + "Background/Background.png").convert()
        self.skyImage = pygame.transform.scale(self.skyImage, (WINDOW_WIDTH, WINDOW_WIDTH))

        self.displaySurface = displaySurface



    def update(self):
        pass


    def draw(self):
        self.displaySurface.blit(self.skyImage, (0, 0))


    def run(self):
        self.update()
        self.draw()