import pygame

class homepage:
    def __init__(self,jm):
        self.screen=jm.screen
        self.image=pygame.image.load('resources/jmhp00.jpg')
        self.jmpf=pygame.image.load('resources/jmpf.png')
        self.jmpt=pygame.image.load('resources/jmpt.png')
        self.rect = self.image.get_rect()
        self.mouse_pos=True

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def playbutton(self):
        if self.mouse_pos:
            self.screen.blit(self.jmpt,(300,350))
        else:
            self.screen.blit(self.jmpf,(300,350))
    
    def mouseinplaybutton(self,tup:tuple):
        if tup[0] in range(300,441) and tup[1] in range(350,490):
            self.mouse_pos=False
        else:
            self.mouse_pos=True

    def playbuttonclicked(self,tup:tuple):
        if tup[0] in range(300,441) and tup[1] in range(350,490):
            return True