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
