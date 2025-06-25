import time

class GameUI:
    def __init__(self, game_client):
        self.client = game_client
        self.round_start_time = None
        self.current_masked_word = None