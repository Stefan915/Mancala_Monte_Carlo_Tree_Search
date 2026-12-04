import Player as p
import arcade
import GameDraw as GD

class Board:

    def __init__(self):
        self.P1 = p.Human(self)
        self.P2 = p.Bot(self)
        self.CurrentPlayer = self.P1

    def Update(self):
        passTurn = False

        # play current player turn
        passTurn = self.CurrentPlayer.MakeDecision()

        # switch players at turn
        if passTurn:
            self.CurrentPlayer = (self.P2) if (self.CurrentPlayer == self.P1) else (self.P1)

    def Draw(self):
        global BOARD_SIZE_X,BOARD_SIZE_Y