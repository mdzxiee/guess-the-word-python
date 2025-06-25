import time

class GameUI:
    def __init__(self, game_client):
        self.client = game_client
        self.round_start_time = None
        self.current_masked_word = None

    def format_word_display(self, masked_word):
        """Formats masked word with underscores and spacing."""
        if not masked_word:
            return "_" * 13
        return ''.join(['_' if char == '*' else char for char in masked_word])

    print("\n========= LEADERBOARD =========")
    print(f"{'Rank':<5}{'Username':<20}{'Wins':<10}{'Games':<10}")
    print("-" * 45)

    if state == "playing_round":
        ...
        print(f"ROUND {round_number}")
        print(f"Word:            {self.format_word_display(self.current_masked_word)}")
        print(f"Lives left:      {lives}")
        print(f"Time left:       {server_time_left} seconds")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        ...


