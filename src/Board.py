import Player as p
import arcade
import copy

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

        passTurn, choice = self.CurrentPlayer.MakeDecision()
        if passTurn and choice in self.GetLegalMoves(self.CurrentPlayer):
            self.ApplyMove(choice)

    def Clone(self):
        board = copy.copy(self)
        board.holes = self.holes.copy()
        return board

    def ApplyMove(self, move):
        extraTurn = self.playMove(move)
        if self.isOver():
            self.gameEnded()
        elif not extraTurn:
            self.CurrentPlayer = self.P2 if self.CurrentPlayer == self.P1 else self.P1

    def Draw(self):
        arcade.draw_lrbt_rectangle_filled(60, 940, 130, 370, arcade.color.ORANGE_PEEL)

        fill_color = arcade.color.BUBBLES
        rim_color = arcade.color.BABY_BLUE

        for x, y, width, height in self.pit_positions.values():
            arcade.draw_ellipse_filled(x, y, width, height, fill_color)
            arcade.draw_ellipse_outline(x, y, width, height, rim_color, 3)

    def initHoles(self):
        self.holes = [4] * 6 + [0] + [4] * 6 + [0]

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
        self.holes[idx] = 0
        currentHole = idx

        for i in range(count):
            currentHole = (currentHole + 1) % 14
            if self.CurrentPlayer == self.P1 and currentHole == 13:
                currentHole = 0
            elif self.CurrentPlayer == self.P2 and currentHole == 6:
                currentHole = 7

            self.holes[currentHole] += 1

        store = 6 if self.CurrentPlayer == self.P1 else 13
        if store - 6 <= currentHole < store and self.holes[currentHole] == 1:
            opposite = 12 - currentHole
            if self.holes[opposite] > 0:
                self.holes[store] += self.holes[opposite] + 1
                self.holes[currentHole] = 0
                self.holes[opposite] = 0

        return currentHole == store

    def getBiggestScore(self):
        if self.holes[6] == self.holes[13]:
            return 0.5,0
        if self.holes[6] > self.holes[13]:
            return 1,self.holes[6]
        return 2,self.holes[13]

    def gameEnded(self):
        if not self.isOver():
            return 0, 0

        for i in range(6):
            self.holes[6] += self.holes[i]
            self.holes[13] += self.holes[i + 7]
            self.holes[i] = 0
            self.holes[i + 7] = 0
        return self.getBiggestScore()

    def isOver(self):
        return not any(self.holes[0:6]) or not any(self.holes[7:13])
    def GetLegalMoves(self, player):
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