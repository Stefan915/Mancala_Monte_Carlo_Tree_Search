#1
class MonteCarloNode:
    def __init__(self,board, parent: "MonteCarloNode | None" = None, move: int | None = None ):
        self.Board = board
        pass

    def IsFullyExplored(self):
        return False

    def MeanReward(self):
        return 0

#1
class MonteCarloTree:
    def SelectAndExpand(self, root: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> MonteCarloNode:
        # coboara prin arbore cu select
        # extinde nodul sau intoarce un nod terminal
        return None

    def Select(self, root: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> MonteCarloNode:
        return None

    def UCT(self, parent: MonteCarloNode, child: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> float:
        return 0

    def Expand(self, node: MonteCarloNode) -> MonteCarloNode:
        return None


class Simulation:  #2
    def Simulate(self, board, currentPlayer: int, policy: str = "random",) -> float:  #2
        # Aplica mutari până la o stare terminala
        # intoarce TerminalReward()
        pass

    def ChooseMove(self, board) -> int:  #2
        # EvaluateMove().
        pass

    def EvaluateMove(self, board, move: int) -> float:  #2
        # ceva ce favorizeaza capturile si turele suplimentare
        pass


# Fitness.py
def TerminalReward(board, currentPlayer: int) -> float:  #2
    # scor intre 0 si 1, 0 daca e final
    pass

# 3
class MonteCarlo:
    def __init__(self,player):
        self.currentPlayer = player
        self.Board = player.MyBoard
        self.Tree = MonteCarloTree()
        self.Simulation = Simulation()
        self.Root = None
        pass


    def Run(self, iterations: int = 1000, exploration: float = 1.414,) -> int | None:
        if self.Board.GameEnded():
            return None

        self.root = MonteCarloNode(self.Board.Clone())

        for _ in range(iterations):
            node = self.Tree.SelectAndExpand(self.root, self.currentPlayer, exploration)
            reward = self.Simulation.Simulate(node.Board, self.currentPlayer)
            self.Backpropagate(node, reward)

        return self.ChooseBestMove(self.root)

    def Backpropagate(self, node: MonteCarloNode, reward: float) -> None:
        # de la node până la radacina: visits += 1, total_reward += reward
        pass

    def ChooseBestMove(self, root: MonteCarloNode) -> int:  #3
        # alege mutarea copilului cu cele mai multe vizite
        # daca nu exista copii, alege o mutare legala
        pass
