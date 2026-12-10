import Player as p
import arcade
import GameDraw as GD
import GameLogic as GL

HOLES_COUNT_SIDE = 7
HOLES_COUNT = HOLES_COUNT_SIDE * 2



class Board:

    def __init__(self):
        self.P1 = p.Human(self)
        settings = p.DIFFICULTY_SETTINGS["mediu"]       
        self.P2 = p.Bot(self, iterations=settings["iterations"], exploration=settings["exploration"], policy="random")
        self.CurrentPlayer = self.P1
        self.holes = []

        self.initHoles()

    def Init(self):
        self.printBoard()

    def Update(self):
        passTurn = False

        # play current player turn
        passTurn, choice = self.CurrentPlayer.MakeDecision()
        print(passTurn)
        # switch players at turn
        if passTurn:
            self.CurrentPlayer = (self.P2) if (self.CurrentPlayer == self.P1) else (self.P1)
            
            self.playMove(choice)
            print(f"game ended:{self.gameEnded()}")
            self.printBoard()

    def Draw(self):
        global BOARD_SIZE_X,BOARD_SIZE_Y


    def initHoles(self):
        for i in range(HOLES_COUNT):
            self.holes.append(i)

    def printBoard(self):
        print("----------------------------------------")
        print("  ",end = "")
        for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
            print(f"{self.holes[i]:>3}",end =" ")

        print()
        print(f"{self.holes[HOLES_COUNT-1]}{" "*HOLES_COUNT_SIDE*4}{self.holes[HOLES_COUNT_SIDE-1]}  ")

        print("  ",end = "") 
        for i in range(0,int(HOLES_COUNT/2)-1):
            print(f"{self.holes[i]:>3}",end =" ")
        
        print()
        print("----------------------------------------")


    def playMove(self, idx):
        count = self.holes[idx]
        for i in range(idx+1,idx+count+1):
            crtIdx = i % HOLES_COUNT
            self.holes[crtIdx] = self.holes[crtIdx] + 1
        self.holes[idx] = 0

    def gameEnded(self):
        P2won = True

        for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
            if self.holes[i] != 0:
                P2won = False
        if P2won:
            for i in range(0,int(HOLES_COUNT/2)-1):
                self.holes[HOLES_COUNT_SIDE-1] = self.holes[HOLES_COUNT_SIDE-1] + self.holes[i]
                self.holes[i] = 0
            return 2, self.holes[HOLES_COUNT-1]


        P1won = True
                
        for i in range(0,int(HOLES_COUNT/2)-1):
            if self.holes[i] != 0:
                P1won = False
        if P1won:
            for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
                self.holes[HOLES_COUNT_SIDE-1] = self.holes[HOLES_COUNT_SIDE-1] + self.holes[i]
                self.holes[i] = 0
            return 1, self.holes[HOLES_COUNT_SIDE-1]
        
        return 0
