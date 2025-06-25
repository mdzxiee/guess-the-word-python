import time


class GameUI:
    def __init__(self, game_client):
        self.client = game_client
        self.round_start_time = None
        self.current_masked_word = None

    def print_header(self, title, width=60):
        """Print a clean header with title"""
        print("\n" + "─" * width)
        print(f"{title:^{width}}")
        print("─" * width)

    def print_box(self, content, width=50):
        """Print content in a simple box"""
        print("┌" + "─" * (width - 2) + "┐")
        for line in content:
            print(f"│ {line:<{width - 4}} │")
        print("└" + "─" * (width - 2) + "┘")

    def display_leaderboard(self):
        try:
            leaderboard = self.client.get_leaderboard()
            if not leaderboard:
                print("\nSorry, no leaderboard data is available right now.")
                input("\nPress Enter to continue...")
                return

            self.print_header("TOP PLAYERS", 60)

            print(f"\n{'#':<4}{'Player':<20}{'Wins':<8}{'Games':<8}{'Win Rate'}")
            print("─" * 50)

            for i, player in enumerate(leaderboard[:5], 1):
                username = getattr(player, 'username', 'Unknown')
                wins = getattr(player, 'wins', 0)
                games = getattr(player, 'gamesPlayed', 0)
                win_rate = f"{(wins / games * 100):.1f}%" if games > 0 else "0%"

                print(f"{i:<4}{username:<20}{wins:<8}{games:<8}{win_rate}")

            print("\nGreat job, everyone! Keep playing to climb the ranks.")
            input("\nPress Enter to continue...")

        except Exception as e:
            print(f"\nOops! We couldn't load the leaderboard right now.")
            print("Please try again in a moment.")
            input("\nPress Enter to continue...")

    def format_word_display(self, masked_word):
        """Formats masked word with underscores and nice spacing."""
        if not masked_word:
            return "_ " * 6 + "_"

        # Add spaces between characters for better readability
        formatted = ""
        for char in masked_word:
            if char == '*':
                formatted += "_ "
            else:
                formatted += char + " "
        return formatted.strip()

    def game_loop(self):
        print("\nWonderful! Let's start playing!")
        print("Take your time and think carefully about each guess.")

        waiting_message_displayed = False

        while True:
            state = self.client.callback_impl._game_state

            if state == "playing_round":
                waiting_message_displayed = False

                server_time_left = self.client.get_time_left()
                if server_time_left <= 0:
                    print("\nTime's up for this round! Don't worry, you'll get the next one.")
                    self.client.callback_impl._game_state = "between_rounds"
                    continue

                round_number = self.client.get_current_round_number()
                self.current_masked_word = self.client.get_masked_word()
                lives = self.client.get_remaining_lives()
                guessed_letters = self.client.get_guessed_letters()

                # Clean game display
                print("\n" + "┌" + "─" * 48 + "┐")
                print(f"│{f'Round {round_number}':^48}│")
                print("├" + "─" * 48 + "┤")
                print(f"│ Word: {self.format_word_display(self.current_masked_word):<38} │")
                print(f"│ Lives remaining: {lives:<30} │")
                print(f"│ Time left: {server_time_left} seconds{'':<25} │")

                if guessed_letters:
                    letters_str = ', '.join(sorted(guessed_letters))
                    if len(letters_str) > 35:
                        letters_str = letters_str[:32] + "..."
                    print(f"│ Letters tried: {letters_str:<32} │")
                else:
                    print(f"│ Letters tried: None yet{'':<26} │")

                print("└" + "─" * 48 + "┘")

                # Friendly input prompt
                letter = input("\nWhat letter would you like to guess? ").strip().lower()

                if len(letter) != 1 or not letter.isalpha():
                    print("\nPlease enter just one letter. Give it another try!")
                    time.sleep(1.5)
                    continue

                try:
                    result = self.client.guess_letter(letter)

                    if result == "already_guessed":
                        print(f"\nYou already tried '{letter.upper()}'. How about a different letter?")
                    elif result == True:
                        self.current_masked_word = self.client.get_masked_word()
                        print(f"\nExcellent! The letter '{letter.upper()}' is in the word!")
                    elif result == "invalid_input":
                        print("\nPlease enter just one letter. You've got this!")
                    elif result == "no_guesses_left":
                        print("\nNo more guesses for this round. Better luck next time!")
                    elif result == "invalid_token":
                        print("\nYour session has expired. Please log in again.")
                        self.client.token = None
                        self.client.username = None
                        break
                    else:
                        print(f"\nNot quite! The letter '{letter.upper()}' isn't in this word. Keep trying!")

                except Exception as e:
                    print(f"\nSomething went wrong with that guess. Let's try again!")
                    time.sleep(0.5)

            elif state == "between_rounds":
                print("\nGet ready for the next round! Taking a short break...")
                time.sleep(2)
                self.current_masked_word = None
                waiting_message_displayed = False

            elif state in ["game_over", "ended"]:
                print("\nThanks for playing! Hope you had fun.")
                print("Returning to the main menu...")
                break

            elif state == "disconnected":
                print("\nLooks like we got disconnected. Please log in again.")
                self.client.token = None
                self.client.username = None
                break

            else:
                if not waiting_message_displayed:
                    print("\nWaiting for other players to join...")
                    print("The game will start soon!")
                    waiting_message_displayed = True
                time.sleep(0.5)

    def show_welcome_screen(self):
        """Display a friendly welcome screen"""
        self.print_header("GUESS THE WORD", 60)
        print("\nWelcome to the most fun word guessing game!")
        print("Challenge yourself and compete with friends.")
        print("\nPlease sign in to start playing:")

    def show_main_menu(self):
        """Display the main menu with a clean design"""
        print(f"\nHello there, {self.client.username}! What would you like to do?")

        menu_items = [
            "┌─────────────────────────────────┐",
            "│  1. Start Playing               │",
            "│  2. View Leaderboard            │",
            "│  3. Sign Out                    │",
            "│  4. Exit Game                   │",
            "└─────────────────────────────────┘"
        ]

        for item in menu_items:
            print(item)

    def get_login_credentials(self):
        """Get login credentials with friendly prompts"""
        print("\n" + "─" * 40)
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        return username, password

    def run(self):
        while self.client._running:
            if not self.client.token:
                self.show_welcome_screen()
                username, password = self.get_login_credentials()

                if not self.client.login(username, password):
                    print("\nHmm, those credentials don't seem right.")
                    print("Please double-check and try again.")
                    time.sleep(2)
                    continue

            self.show_main_menu()
            choice = input("\nPlease choose an option (1-4): ").strip()

            if choice == "1":
                print("\nLooking for a game to join...")
                if self.client.join_game():
                    self.game_loop()
                else:
                    print("Couldn't join a game right now. Please try again!")

            elif choice == "2":
                self.display_leaderboard()

            elif choice == "3":
                self.client.logout()
                self.client.token = None
                self.client.username = None
                print("\nYou've been signed out successfully.")
                print("Thanks for playing! Come back anytime.")
                time.sleep(1.5)

            elif choice == "4":
                if self.client.token:
                    self.client.logout()
                print("\nThanks for playing Guess the Word!")
                print("We hope you had a great time. See you soon!")
                self.client._running = False

            else:
                print("\nPlease choose a number from 1 to 4.")
                time.sleep(1)