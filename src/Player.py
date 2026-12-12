import MonteCarlo as MC
import Input as I
import random
DIFFICULTY_SETTINGS = {
    "usor": {"iterations": 200, "exploration": 1.414},
    "mediu": {"iterations": 1000, "exploration": 1.414},
    "greu": {"iterations": 5000, "exploration": 1.414},
}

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
        i = int(input())
        return True, i

        if I.mousePressed:
            print(str(I.mouseX) + " " + str(I.mouseY) + "\n")
            return True, i
        return False, 0
        

class Bot(Player):
    def __init__(self, board, iterations: int = 1000, exploration: float = 1.414, policy: str = "random"):
        super().__init__(board)
        self.Iterations = iterations
        self.Exploration = exploration
        self.Policy = policy


    def MakeDecision(self):

        return True, self.MonteCarlo.ChooseBestMove()
        bestmove = self.MonteCarlo.Run(iterations=self.Iterations, exploration=self.Exploration, policy=self.Policy)
        
        if bestmove is None:
            return False, None
        
        return True, bestmove
