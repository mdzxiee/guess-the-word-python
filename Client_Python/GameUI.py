import time


class GameUI:
   def __init__(self, game_client):
       self.client = game_client
       self.round_start_time = None
       self.current_masked_word = None


   def display_leaderboard(self):
       try:
           leaderboard = self.client.get_leaderboard()
           if not leaderboard:
               print("\n[!] No leaderboard data available.")
               return


           print("\n========= LEADERBOARD =========")
           print(f"{'Rank':<5}{'Username':<20}{'Wins':<10}{'Games':<10}")
           print("-" * 45)


           for i, player in enumerate(leaderboard[:5], 1):
               username = getattr(player, 'username', 'N/A')
               wins = getattr(player, 'wins', 0)
               games = getattr(player, 'gamesPlayed', 0)
               print(f"{i:<5}{username:<20}{wins:<10}{games:<10}")


       except Exception as e:
           print(f"\n[!] Error loading leaderboard: {e}")


   def format_word_display(self, masked_word):
       """Formats masked word with underscores and spacing."""
       if not masked_word:
           return "_" * 13
       return ''.join(['_' if char == '*' else char for char in masked_word])


   def game_loop(self):
       print("\n[+] Game started. Good luck!")


       waiting_message_displayed = False


       while True:
           state = self.client.callback_impl._game_state


           if state == "playing_round":
               waiting_message_displayed = False  # Reset flag


               server_time_left = self.client.get_time_left()
               if server_time_left <= 0:
                   print("\n[!] Time's up for this round!")
                   self.client.callback_impl._game_state = "between_rounds"
                   continue


               round_number = self.client.get_current_round_number()
               self.current_masked_word = self.client.get_masked_word()
               lives = self.client.get_remaining_lives()
               guessed_letters = self.client.get_guessed_letters()


               # Game display
               print("\n" + "=" * 30)
               print(f"ROUND {round_number}")
               print("=" * 30)
               print(f"Word:            {self.format_word_display(self.current_masked_word)}")
               print(f"Lives left:      {lives}")
               print(f"Time left:       {server_time_left} seconds")
               print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")


               # Input
               letter = input("\nGuess a letter: ").strip().lower()


               if len(letter) != 1 or not letter.isalpha():
                   print("[!] Invalid input. Enter a single letter.")
                   time.sleep(1)
                   continue


               try:


                   result = self.client.guess_letter(letter)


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
                       print("[!] Session expired. Please log in again.")
                       self.client.token = None
                       self.client.username = None
                       break
                   else:
                       print(f"\n[✗] Sorry, '{letter}' is not in the word.")




               except Exception as e:
                   print(f"Error processing guess: {e}")


                   time.sleep(0.5)


           elif state == "between_rounds":
               print("\n[~] Waiting for the next round...")
               time.sleep(2)
               self.current_masked_word = None
               waiting_message_displayed = False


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


   def run(self):
       while self.client._running:
           if not self.client.token:
               print("\n========== GUESS THE WORD ==========")
               username = input("Username: ").strip()
               password = input("Password: ").strip()
               if not self.client.login(username, password):
                   continue


           print(f"\nWelcome, {self.client.username}!")
           print("------------------------------------")
           print("1. Join Game")
           print("2. View Leaderboard")
           print("3. Logout")
           print("4. Exit")
           print("------------------------------------")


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
               print("[✓] Logged out successfully.")
           elif choice == "4":
               if self.client.token:
                   self.client.logout()
               print("\n[+] Goodbye! Thanks for playing.")
               self.client._running = False
           else:
               print("[!] Invalid choice. Please try again.")

