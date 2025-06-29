import sys
from omniORB import CORBA
import CosNaming
import GuessTheWord_idl
from GameClient import GameClient
from GameUI import GameUI

def main():
    try:
        # Initialize ORB
        orb = CORBA.ORB_init(sys.argv, CORBA.ORB_ID)

        # Connect to NameService
        obj = orb.string_to_object("corbaloc::100.115.41.83:4444/NameService")
        nc = obj._narrow(CosNaming.NamingContextExt)
        if nc is None:
            print("Failed to narrow NamingContext")
            return

        # Resolve and narrow GameService
        game_obj = nc.resolve_str("GameService")
        game_service = game_obj._narrow(GuessTheWord_idl._0_GuessTheWord.GameService)
        if game_service is None:
            print("Failed to narrow GameService object reference")
            return

        # Resolve and narrow AuthService
        auth_obj = nc.resolve_str("AuthService")
        auth_service = auth_obj._narrow(GuessTheWord_idl._0_GuessTheWord.AuthService)
        if auth_service is None:
            print("Failed to narrow AuthService object reference")
            return

        # Initialize game
        client = GameClient(orb, auth_service, game_service)
        ui = GameUI(client)
        ui.run()

    except Exception as e:
        print(f"Error starting client: {e}")

if __name__ == "__main__":
    main()
