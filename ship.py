import pygame

class Ship():

    def __init__(self, ai_settings, screen):
        """initialize and starting position of ship"""

        self.screen = screen
        self.ai_settings = ai_settings

        #ship image 

        self.image = pygame.image.load('python/alien_invasion/images/ship.bmp')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #starting ship at the bottom centre of the screen

        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        #decimal value for the ship's centre
        self.centre = float(self.rect.centerx)

        # Flag
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """position based on the movement flag"""

        #updating ship's centre value, not the rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.centre += self.ai_settings.ship_speed_factor

        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.centre -= self.ai_settings.ship_speed_factor

        #upfating rect object from self.centre
        self.rect.centerx = self.centre

    def blitme(self):
        """draw ship at current location"""

        self.screen.blit(self.image, self.rect)