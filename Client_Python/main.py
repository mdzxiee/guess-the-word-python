import sys
from omniORB import CORBA
import GuessTheWord_idl
from GameClient import GameClient
from GameUI import GameUI

def main():
    orb = CORBA.ORB_init(sys.argv, CORBA.ORB_ID)

    obj = orb.string_to_object("corbaloc:iiop:1.2@127.0.0.1:10000/GameService")
    game_service = obj._narrow(GuessTheWord_idl._0_GuessTheWord.GameService)
    if game_service is None:
        print("Failed to narrow GameService object reference")
        return

    auth_obj = orb.string_to_object("corbaloc:iiop:1.2@127.0.0.1:10000/AuthService")
    auth_service = auth_obj._narrow(GuessTheWord_idl._0_GuessTheWord.AuthService)
    if auth_service is None:
        print("Failed to narrow AuthService object reference")
        return

    client = GameClient(orb, auth_service, game_service)
    ui = GameUI(client)
    ui.run()

    if __name__ == "__main__":
        main()