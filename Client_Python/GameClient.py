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

