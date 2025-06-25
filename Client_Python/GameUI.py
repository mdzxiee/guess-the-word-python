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

    if result == "already_guessed":
        print(f"\nYou already guessed the letter '{letter}'. Try a different one.")
    elif result == True:
        self.current_masked_word = self.client.get_masked_word()
        print(f"\n[✓] Good job! The word contains '{letter}'.")
    elif result == "invalid_input":
        print("[!] Invalid input. Enter a single letter.")
    elif result == "no_guesses_left":
        print("[✗] No guesses left for this round.")
    elif result == "invalid_token":
        ...
    else:
        print(f"\n[✗] Sorry, '{letter}' is not in the word.")

    elif state == "between_rounds":
    print("\n[~] Waiting for the next round...")
    time.sleep(2)
    self.current_masked_word = None

    elif state in ["game_over", "ended"]:
    print("\n[×] Game over. Returning to main menu.")
    break

elif state == "disconnected":
print("\n[!] Disconnected. Please log in again.")
self.client.token = None
self.client.username = None
break

else:
    if not waiting_message_displayed:
        print("\n[~] Waiting for the game to start...")
        waiting_message_displayed = True
    time.sleep(0.5)

print(f"\nWelcome, {self.client.username}!")
print("------------------------------------")
print("1. Join Game")
print("2. View Leaderboard")
print("3. Logout")
print("4. Exit")
print("------------------------------------")






