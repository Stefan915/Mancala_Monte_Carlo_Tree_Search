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

#2
class Simulation:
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


    def Run(self, iterations: int = 1000, exploration: float = 1.414, policy: str = "random") -> int | None:
        if iterations < 0:
            raise ValueError("Numarul de iteratii nu poate fi negativ.")

        if exploration < 0:
            raise ValueError("Factorul de explorare nu poate fi negativ.")

        self.Root = None

        if self.Board.GameEnded():
            return None

        self.Root = MonteCarloNode(self.Board.Clone())

        if not self.Root.Board.GetLegalMoves():
            return None

        rootPlayerId = self.Root.Board.CurrentPlayerId
        
        for _ in range(iterations):
            node = self.Tree.SelectAndExpand(self.Root, rootPlayerId, exploration)
            if node is None:
                raise RuntimeError("SelectAndExpand trebuie sa intoarca un nod.")
            # facem o copie ca sa nu modificam tabla
            simulationBoard = node.Board.Clone()
            reward = self.Simulation.Simulate(simulationBoard, rootPlayerId, policy = policy)
            if reward is None:
                raise RuntimeError("Simulate trebuie sa intoarca o recompensa numerica.")
            self.Backpropagate(node, reward)

        return self.ChooseBestMove(self.Root)

    def Backpropagate(self, node: MonteCarloNode, reward: float) -> None:
        currentNode = node

        while currentNode is not None:
            currentNode.Visits += 1
            currentNode.TotalReward += reward
            currentNode = currentNode.Parent

    def ChooseBestMove(self, root: MonteCarloNode) -> int | None:
        # alege mutarea copilului cu cele mai multe vizite
        if root.Children:
            bestChild = max(root.Children, key=lambda child: child.Visits)
            return bestChild.Move

        # daca nu exista copii, alege o mutare legala
        legalMoves = root.Board.GetLegalMoves()

        if not legalMoves:
            return None

        return legalMoves[0]
