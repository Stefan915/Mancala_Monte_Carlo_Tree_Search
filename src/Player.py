import MonteCarlo as MC
import Input as I
import random

class Player:
    def __init__(self,board):
        self.MyBoard = board
        self.MonteCarlo = MC.MonteCarlo(self)
        self.HasAditionalMove = False
        pass

    def MakeDecision(self):
        print("SHOULD NOT GET HERE")
        pass


class Human(Player):

    def MakeDecision(self):
        if not I.mousePressed:
            return False, None

        for index in self.MyBoard.GetLegalMoves(self):
            x, y, width, height = self.MyBoard.pit_positions[index]
            dx = (I.mouseX - x) / (width / 2)
            dy = (I.mouseY - y) / (height / 2)
            if dx * dx + dy * dy <= 1:
                return True, index

        return False, None


class Bot(Player):
    def __init__(self, board, iterations: int = 1000, exploration: float = 1.414):
        super().__init__(board)
        self.Iterations = iterations
        self.Exploration = exploration


    def MakeDecision(self):

        legal_moves = self.MyBoard.GetLegalMoves(self)
        if not legal_moves:
            return False, None

        return True, random.choice(legal_moves)