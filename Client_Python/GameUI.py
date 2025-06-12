import time

class GameUI:
    def __init__(self, game_client):
        self.client = game_client

    def display_leaderboard(self):
        try:
            leaderboard = self.client.get_leaderboard()
            if not leaderboard:
                print("No leaderboard data available")
                return

            print("\n=== LEADERBOARD ===")
            print(f"{'Rank':<5}{'Username':<20}{'Wins':<10}{'Games':<10}")

            for i, player in enumerate(leaderboard[:5], 1):
                username = getattr(player, 'username', 'N/A')
                wins = getattr(player, 'wins', 0)
                games = getattr(player, 'gamesPlayed', 0)
                print(f"{i:<5}{username:<20}{wins:<10}{games:<10}")

        except Exception as e:
            print(f"Error loading leaderboard: {e}")

    def game_loop(self):
        print("\nGame started! Type 'quit' anytime to leave the game.")
        round_start_time = time.time()

        while True:
            state = self.client.callback_impl._game_state

            if state == "playing_round":
                if time.time() - round_start_time >= 30:
                    print("\nTime's up for this round!")
                    self.client.callback_impl._game_state = "between_rounds"
                    continue

                round_number = self.client.get_current_round_number()
                masked_word = self.client.get_masked_word()
                lives = self.client.get_remaining_lives()
                time_left = max(0, 30 - int(time.time() - round_start_time))
                guessed_letters = self.client.get_guessed_letters()

                print(f"\n--- ROUND {round_number} ---")
                print(f"Word length: {len(masked_word)} letters")
                print(f"Word: {masked_word}")
                print(f"Lives left: {lives}")
                print(f"Time left: {time_left} seconds")
                print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

                letter = input("Guess a letter (or 'quit' to leave): ").strip().lower()

                if letter == "quit":
                    self.client.leave_game()
                    print("Leaving game lobby...")
                    break

                if len(letter) != 1 or not letter.isalpha():
                    print("Invalid input. Please enter a single alphabetical letter.")
                    continue

                success = self.client.guess_letter(letter)
                if not success:
                    print("Try a different letter.")

                elif state == "between_rounds":
                    print("\nWaiting for next round to start...")
                    time.sleep(2)
                    round_start_time = time.time()

                elif state == "game_over":
                    print("\nGame over! Returning to main menu.")
                    break

                elif state == "ended":
                    print("\nGame over. Returning to main menu.")
                    break

                elif state == "disconnected":
                    print("\nSession disconnected. Please log in again.")
                    self.client.token = None
                    self.client.username = None
                    break

                else:
                    print("\nWaiting for game to start...")
                    time.sleep(2)

        def run(self):
            while self.client._running:
                if not self.client.token:
                    print("\n=== Guess The Word ===")
                    username = input("Username: ").strip()
                    password = input("Password: ").strip()
                    if not self.client.login(username, password):
                        continue

                    print(f"\nWelcome {self.client.username}!")
                    print("1. Join Game")
                    print("2. View Leaderboard")
                    print("3. Logout")
                    print("4. Exit")

                    choice = input("Choose an option: ").strip()

                    if choice == "1":
                        if self.client.join_game():
                            self.game_loop()
                    elif choice == "2":
                        self.display_leaderboard()
                    elif choice == "3":
                        self.client.logout()
                        self.client.token = None
                        self.client.username = None
                    elif choice == "4":
                        if self.client.token:
                            self.client.logout()
                        print("Goodbye!")
                        self.client._running = False
                    else:
                        print("Invalid choice. Please try again.")

























