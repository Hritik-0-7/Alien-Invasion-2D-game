class Settings():
    """all setting of the game"""

    def __init__(self):

        #screen setting
        self.screen_width = 1920
        self.screen_height = 1080
        self.bg_color = (0,0,0)
        
        # ship speed
        self.ship_speed_factor = 1.5

        # bullet
        self.bullet_speed_factor = 1
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = 60, 60,60