import time


class GameUI:
    def __init__(self, game_client):
        self.client = game_client
        self.round_start_time = None
        self.current_masked_word = None

    def print_header(self, title, width=60):
        print("\n" + "─" * width)
        print(f"{title:^{width}}")
        print("─" * width)

    def print_box(self, content, width=50):
        print("┌" + "─" * (width - 2) + "┐")
        for line in content:
            print(f"│ {line:<{width - 4}} │")
        print("└" + "─" * (width - 2) + "┘")

    def display_leaderboard(self):
        try:
            leaderboard = self.client.get_leaderboard()
            if not leaderboard:
                print("\nNo leaderboard data available. Play a game to appear here!")
                input("\nPress Enter to continue...")
                return

            self.print_header("LEADERBOARD", 60)

            players_with_stats = []
            for player in leaderboard:
                win_rate = (player.wins / player.gamesPlayed * 100) if player.gamesPlayed > 0 else 0
                players_with_stats.append({
                    'player': player,
                    'win_rate': win_rate,
                    'wins': player.wins,
                    'games': player.gamesPlayed
                })

            players_with_stats.sort(key=lambda x: (-x['win_rate'], -x['wins'], x['games']))

            all_zero_wins = all(player['wins'] == 0 for player in players_with_stats)

            print(f"\n{'Rank':<6}{'Player':<20}{'Wins':<8}{'Games':<8}{'Win Rate'}")
            print("─" * 50)

            if all_zero_wins:
                displayed_count = 0
                for player_data in players_with_stats:
                    player = player_data['player']
                    username = player.username
                    wins = player.wins
                    games = player.gamesPlayed
                    win_rate = f"{player_data['win_rate']:.1f}%"
                    print(f"{'0':<6}{username:<20}{wins:<8}{games:<8}{win_rate}")
                    displayed_count += 1

                    if displayed_count >= 20:
                        break
                print("\nNo games won yet! Be the first to win and claim #1!")
            else:
                current_rank = 1
                displayed_count = 0
                previous_win_rate = None
                previous_wins = None

                for i, player_data in enumerate(players_with_stats):
                    player = player_data['player']
                    username = player.username
                    wins = player_data['wins']
                    games = player_data['games']
                    win_rate_value = player_data['win_rate']
                    win_rate = f"{win_rate_value:.1f}%"

                    if previous_win_rate is not None and previous_wins is not None:
                        if win_rate_value != previous_win_rate or wins != previous_wins:
                            current_rank += 1

                    if current_rank <= 5:
                        print(f"{current_rank:<6}{username:<20}{wins:<8}{games:<8}{win_rate}")
                        displayed_count += 1
                    elif current_rank == 6 and previous_win_rate == win_rate_value and previous_wins == wins:
                        print(f"{'5':<6}{username:<20}{wins:<8}{games:<8}{win_rate}")
                        displayed_count += 1
                    else:
                        break

                    previous_win_rate = win_rate_value
                    previous_wins = wins

                    if displayed_count >= 20:
                        break

                print(f"\nShowing top performers. Climb the ranks by improving your win rate!")

            input("\nPress Enter to continue...")

        except Exception as e:
            print(f"\nError loading leaderboard: {str(e)}")
            input("\nPress Enter to continue...")

    def format_word_display(self, masked_word):
        if not masked_word:
            return "_ " * 6 + "_"
        return " ".join(char if char != '*' else '_' for char in masked_word)

    def game_loop(self):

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

                print("┌" + "─" * 56)
                print(f"│{f'Round {round_number}':^56}│")
                print("├" + "─" * 56 + "┤")
                print(f"│ Word: {self.format_word_display(self.current_masked_word):<49}│")
                print(f"│ Lives remaining: {lives:<28}{'':<10}│")
                print(f"│ Time left: {server_time_left} seconds{'':<34}│")

                if guessed_letters:
                    letters_str = ', '.join(sorted(guessed_letters))
                    if len(letters_str) > 44:
                        letters_str = letters_str[:43] + "..."
                    print(f"│ Letters tried: {letters_str:<37} │")
                else:
                    print(f"│ Letters tried: None yet{'':<31} │")

                print("└" + "─" * 56 + "┘")

                letter = input("\nWhat letter would you like to guess? ").strip().lower()

                if len(letter) != 1 or not letter.isalpha():
                    print("\nPlease enter just one letter. Give it another try!")
                    continue

                try:
                    result = self.client.guess_letter(letter)

                    if result == "already_guessed":
                        print(f"\nYou already tried '{letter.upper()}'. Try a different one.")
                    elif result is True:
                        self.current_masked_word = self.client.get_masked_word()
                        print(f"\n[✓] Good job! The word contains '{letter}'.")
                    elif result is False:
                        print(f"\n[✗] Sorry, '{letter}' is not in the word.")
                    elif result == "invalid_input":
                        print("[!] Invalid input. Enter a single letter.")
                    elif result == "no_guesses_left":
                        print("[✗] No guesses left for this round.")
                    elif result == "invalid_token":
                        print("[!] Session expired. Please log in again.")
                        self.client.token = None
                        self.client.username = None
                        break

                except Exception as e:
                    print(f"Error processing guess: {e}")

            elif state == "between_rounds":
                print("\nGet ready for the next round! Taking a short break...")
                time.sleep(0.5)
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
                    print("\nThe game will start soon!")
                    waiting_message_displayed = True

    def show_welcome_screen(self):
        self.print_header("GUESS THE WORD", 60)
        print("\nWelcome to the most fun word guessing game!")
        print("Challenge yourself and compete with friends.")
        print("\nPlease sign in to start playing:")

    def show_main_menu(self):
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
                    time.sleep(0.5)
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
                time.sleep(1)

            elif choice == "4":
                if self.client.token:
                    self.client.logout()
                print("\nThanks for playing Guess the Word!")
                print("We hope you had a great time. See you soon!")
                self.client._running = False

            else:
                print("\nPlease choose a number from 1 to 4.")