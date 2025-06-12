import sys
from omniORB import CORBA
import GuessTheWord_idl
from GameClient import GameClient
from GameUI import GameUI

def main():
    orb = CORBA.ORB_init(sys.argv, CORBA.ORB_ID)
    if __name__ == "__main__":
        main()