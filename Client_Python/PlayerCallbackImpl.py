from GuessTheWord_idl import _0_GuessTheWord__POA

class PlayerCallbackImpl(_0_GuessTheWord__POA.PlayerCallback):

    def __init__(self):
        super().__init__()
        self._game_state = None

    def onGameStarted(self, gameId):
        print(f"\n[Game Started] Game ID: {gameId}")
        self._game_state = "playing"

