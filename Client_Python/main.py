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

    if __name__ == "__main__":
        main()