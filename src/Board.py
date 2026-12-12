import Player as p
import arcade
import GameDraw as GD
import GameLogic as GL

ITERATIONS = 1000
HOLES_COUNT_SIDE = 7
HOLES_COUNT = HOLES_COUNT_SIDE * 2

class Board:

    def __init__(self):
        self.P1 = p.Human(self)
        self.P2 = p.Bot(self, ITERATIONS, exploration=1.414)
        self.CurrentPlayer = self.P1
        self.holes = []

        self.initHoles()

    def Init(self):
        self.printBoard()

    def Update(self):
        if self.isOver():
            return

        # play current player turn
        passTurn, choice = self.CurrentPlayer.MakeDecision()
        # switch players at turn
        if passTurn and choice in self.GetLegalMoves(self.CurrentPlayer):
            extra_turn = self.playMove(choice)
            print(f"game ended:{self.gameEnded()}")
            self.printBoard()

            if not extra_turn and not self.isOver():
                print("Passed turn")
                self.CurrentPlayer = (self.P2) if (self.CurrentPlayer == self.P1) else (self.P1)


    def Draw(self):
        arcade.draw_lrbt_rectangle_filled(60, 940, 130, 370, arcade.color.ORANGE_PEEL)

        fill_color = arcade.color.BUBBLES
        rim_color = arcade.color.BABY_BLUE

        for x, y, width, height in self.pit_positions.values():
            arcade.draw_ellipse_filled(x, y, width, height, fill_color)
            arcade.draw_ellipse_outline(x, y, width, height, rim_color, 3)

    def initHoles(self):
        for i in range(HOLES_COUNT):
            self.holes.append(i)

    def printBoard(self):
        print("----------------------------------------")
        print("  ",end = "")
        for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
            print(f"{self.holes[i]:>3}",end =" ")

        print("")
        print(f"{self.holes[HOLES_COUNT-1]} {" "*HOLES_COUNT_SIDE*4} {self.holes[HOLES_COUNT_SIDE-1]}  ")

        print("  ",end = "")
        for i in range(0,int(HOLES_COUNT/2)-1):
            print(f"{self.holes[i]:>3}",end =" ")

        print()
        print("----------------------------------------")


    def playMove(self, idx):
        count = self.holes[idx]
        self.holes[idx] = 0  # Golim groapa înainte de distribuire
        currentHole = idx

        for i in range(count):
            currentHole = (currentHole + 1) % 14
            if self.CurrentPlayer == self.P1 and currentHole == 13:
                currentHole = 0
            elif self.CurrentPlayer == self.P2 and currentHole == 6:
                currentHole = 7

            self.holes[currentHole] += 1

        if self.CurrentPlayer == self.P1 and currentHole == 6:
            return True
        elif self.CurrentPlayer == self.P2 and currentHole == 13:
            return True
        return False

    def getBiggestScore(self):
        if self.holes[6] == self.holes[13]:
            return 0.5,0
        if self.holes[6] > self.holes[13]:
            return 1,self.holes[6]
        return 2,self.holes[13]

    def gameEnded(self):
        P2won = True

        for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
            if self.holes[i] != 0:
                P2won = False
        if P2won:
            for i in range(0,int(HOLES_COUNT/2)-1):
                self.holes[13] = self.holes[13] + self.holes[i]
                self.holes[i] = 0
            return self.getBiggestScore()


        P1won = True

        for i in range(0,int(HOLES_COUNT/2)-1):
            if self.holes[i] != 0:
                P1won = False
        if P1won:
            for i in range(int(HOLES_COUNT)-2,int(HOLES_COUNT/2)-1,-1):
                self.holes[6] = self.holes[6] + self.holes[i]
                self.holes[i] = 0
            return self.getBiggestScore()

        return 0,0
    def isOver(self):
        return not any(self.holes[0:6]) or not any(self.holes[7:13])
    def GetLegalMoves(self, player:p.Player):
        availableMoves = []

        if player == self.P1:
            for i in range(0,6):
                if self.holes[i]>0:
                    availableMoves.append(i)
        else:
            for i in range(7,13):
                    if self.holes[i]>0:
                        availableMoves.append(i)
        return availableMoves

    def simulatePieceMove(self,piece, player):
        count = self.holes[piece]
        currentHole = piece
        for i in range(count):
            currentHole = (currentHole + 1) % 14
            if player == self.P1:
                if(currentHole == 13):
                    currentHole = 0
            if player == self.P2:
                if(currentHole == 6):
                    currentHole = 7
        return currentHole