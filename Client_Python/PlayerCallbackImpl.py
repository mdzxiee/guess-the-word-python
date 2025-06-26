from GuessTheWord_idl import _0_GuessTheWord__POA

class PlayerCallbackImpl(_0_GuessTheWord__POA.PlayerCallback):

    def __init__(self):
        super().__init__()
        self._game_state = "lobby"
        self.current_game_id = None

    def onGameStarted(self, gameId):
        print(f"\n[Game Started] Game ID: {gameId}")
        self.current_game_id = gameId
        self._game_state = "playing"

    def onGameEnded(self, gameId, winnerUsername):
        if winnerUsername:
            print(f"\n[Game Over] Winner: {winnerUsername}")
        else:
            print("\n[Game Over] No winner this game")
        self._game_state = "ended"
        self.current_game_id = None

    def onGameRoundStarted(self, gameId):
        print(f"\n[Round Started] Game ID: {gameId}")
        self.current_game_id = gameId
        self._game_state = "playing_round"

    def onGameRoundEnded(self, gameId, winnerUsername):
        if winnerUsername != "!none":
            print(f"\n[Round Over] Winner: {winnerUsername}")
        else:
            print("\n[Round Over] No winner this round")
        self._game_state = "between_rounds"

    def onSessionInvalidated(self):
        print("\n[Session Invalidated] You have been logged out")
        self._game_state = "disconnected"
        self.current_game_id = None

    def onGameResume(self):
        print("\n[Game Resumed]")
        self._game_state = "playing_round"

    def notifyNotEnoughPlayers(self):
        print("\n[Error] Not enough players joined the game")
        self._game_state = "lobby"
        self.current_game_id = None