import threading
import time
import omniORB
from omniORB import CORBA
import GuessTheWord_idl
from PlayerCallbackImpl import PlayerCallbackImpl


class GameClient:
    def __init__(self, orb, auth_service, game_service):
        self.orb = orb
        self.auth_service = auth_service
        self.game_service = game_service
        self.token = None
        self.username = None
        self.callback_impl = None
        self.callback_obj = None
        self._running = True
        self._orb_thread = None
        self.start_orb_loop()

    def start_orb_loop(self):
        def orb_loop():
            try:
                self.orb.run()
            except Exception as e:
                print(f"ORB loop terminated: {e}")

        if not self._orb_thread:
            self._orb_thread = threading.Thread(target=orb_loop, daemon=True)
            self._orb_thread.start()

    def login(self, username, password):
        try:
            self.callback_impl = PlayerCallbackImpl()
            poa = self.orb.resolve_initial_references("RootPOA")
            poa_manager = poa._get_the_POAManager()
            poa_manager.activate()

            self.callback_obj = self.callback_impl._this()
            self.token = self.auth_service.login(username, password)

            self.auth_service.registerCallback(self.token, self.callback_obj)

            self.username = self.auth_service.getUsernameByToken(self.token)
            self.callback_impl.username = self.username
            print(f"Logged in successfully as {self.username}")
            return True
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidCredentialsException as e:
            print(f"Login failed: {e.message}")
            return False
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Callback registration failed: {e.message}")
            return False
        except Exception as e:
            print(f"Unexpected error during login: {e}")
            return False

    def logout(self):
        if self.token:
            try:
                self.auth_service.logout(self.token)
                print("Logged out successfully")
                return True
            except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
                print(f"Logout failed: {e.message}")
                return False
        return True

    def is_token_valid(self):
        if not self.token:
            return False
        try:
            return self.auth_service.isTokenValid(self.token)
        except Exception as e:
            print(f"Error checking token validity: {str(e)}")
            return False

    def get_user_role(self):
        if not self.token:
            return "player"
        try:
            return self.auth_service.getUserRole(self.token)
        except Exception as e:
            print(f"Error getting user role: {str(e)}")
            return "player"

    def is_player_in_game(self):
        try:
            return self.game_service.isPlayerInGame(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return False
        except Exception as e:
            print(f"Error checking game status: {str(e)}")
            return False

    def join_game(self):
        try:
            self.game_service.joinLobby(self.token)
            print("Joined game lobby. Waiting for players...")
            return True
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return False
        except GuessTheWord_idl._0_GuessTheWord.exceptions.NotEnoughPlayersException as e:
            print(f"Not enough players: {e.message}")
            return False
        except Exception as e:
            print(f"Error joining game: {str(e)}")
            return False

    def leave_game(self):
        try:
            self.game_service.leaveLobby(self.token)
            print("Left the game lobby")
            return True
        except Exception as e:
            print(f"Error leaving game: {str(e)}")
            return False

    def get_masked_word(self):
        try:
            return self.game_service.getMaskedWord(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return None
        except Exception as e:
            print(f"Error getting masked word: {str(e)}")
            return None

    def get_remaining_lives(self):
        try:
            return self.game_service.getRemainingLives(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return -1
        except Exception as e:
            print(f"Error getting remaining lives: {str(e)}")
            return -1

    def get_time_left(self):
        try:
            return self.game_service.getTimeLeft(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return -1
        except Exception as e:
            print(f"Error getting time left: {str(e)}")
            return -1

    def get_current_round_number(self):
        if not self.token:
            print("Not logged in.")
            return 0
        try:
            return self.game_service.getCurrentRoundNumber(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid token when getting current round number: {e.message}")
            return 0
        except Exception as e:
            print(f"Error getting current round number: {str(e)}")
            return 0

    def get_current_wins(self):
        if not self.token:
            print("Not logged in.")
            return 0
        try:
            return self.game_service.getCurrentWins(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid token when getting current wins: {e.message}")
            return 0
        except Exception as e:
            print(f"Error getting current wins: {str(e)}")
            return 0

    def guess_letter(self, letter):
        if not isinstance(letter, str) or len(letter) != 1:
            return "invalid_input"

        try:
            # Store the current masked word before guessing
            old_masked_word = self.get_masked_word()

            # Make the guess (returns None since Java method is void)
            self.game_service.guessLetter(self.token, letter.upper())

            # Get the new masked word after guessing
            new_masked_word = self.get_masked_word()

            # Check if the letter appears in the newly revealed letters
            letter_upper = letter.upper()
            was_correct = False

            # Compare each character position
            if new_masked_word and old_masked_word and len(new_masked_word) == len(old_masked_word):
                for old_char, new_char in zip(old_masked_word, new_masked_word):
                    if old_char == '*' and new_char == letter_upper:
                        was_correct = True
                        break

            return was_correct

        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException:
            return "invalid_token"
        except GuessTheWord_idl._0_GuessTheWord.exceptions.LetterAlreadyGuessedException:
            return "already_guessed"
        except GuessTheWord_idl._0_GuessTheWord.exceptions.NoGuessLeftException:
            return "no_guesses_left"
        except Exception as e:
            print(f"Error guessing letter: {str(e)}")
            return "error"

    def get_guessed_letters(self):
        try:
            return self.game_service.getGuessedLetters(self.token)
        except GuessTheWord_idl._0_GuessTheWord.exceptions.InvalidTokenException as e:
            print(f"Invalid session: {e.message}")
            return []
        except Exception as e:
            print(f"Error getting guessed letters: {str(e)}")
            return []

    def get_leaderboard(self):
        try:
            leaderboard = self.game_service.getLeaderboard()
            return leaderboard
        except Exception as e:
            print(f"Error getting leaderboard: {str(e)}")
            return None