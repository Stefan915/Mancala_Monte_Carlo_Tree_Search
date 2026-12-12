import random as rand
import copy
import Board as bd
import Fitness as f
import math

#1
class MonteCarloNode:
    def __init__(self, board, parent= None, move=None ):
        self.Board = board
        self.Parent = parent
        self.Move = move
        self.Children = []
        self.Visits = 0
        self.TotalReward = 0
        self.PlayerToMove = 1 if board.CurrentPlayer == board.P1 else 2

        if board.isOver():
            self.UntriedMoves = []
        else:
            self.UntriedMoves = board.GetLegalMoves(board.CurrentPlayer)

    def IsFullyExplored(self):
        return len(self.UntriedMoves) == 0

    def MeanReward(self):
        if self.Visits == 0:
            return 0.0
        return self.TotalReward / self.Visits

#1
class MonteCarloTree:
    def SelectAndExpand(self, root: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> MonteCarloNode:
        # coboara prin arbore cu select
        # extinde nodul sau intoarce un nod terminal
        node = root

        while not node.Board.isOver():
            if not node.IsFullyExplored():
                return self.Expand(node)
            node = self.Select(node, currentPlayer, explorationFactor)
        return node

    def Select(self, root: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> MonteCarloNode:
        return max(root.Children, key=lambda child: self.UCT(root, child, currentPlayer, explorationFactor))

    def UCT(self, parent: MonteCarloNode, child: MonteCarloNode, currentPlayer: int, explorationFactor: float) -> float:
        if child.Visits == 0:
            return float("inf")
        exploitation = child.MeanReward()

        if parent.PlayerToMove == currentPlayer:
            exploitation = 1.0 - exploitation
        exploration = explorationFactor * math.sqrt(math.log(max(1, parent.Visits)) / (child.Visits))
        return exploitation + exploration

    def Expand(self, node: MonteCarloNode) -> MonteCarloNode:
        move = rand.choice(node.UntriedMoves)

        newBoard = copy.deepcopy(node.Board)
        extraTurn = newBoard.playMove(move)

        if not extraTurn:
            if newBoard.CurrentPlayer == newBoard.P1:
                newBoard.CurrentPlayer = newBoard.P2
            else:
                newBoard.CurrentPlayer = newBoard.P1

        child = MonteCarloNode(newBoard, node, move)

        node.UntriedMoves.remove(move)
        node.Children.append(child)
        return child

#2

class Simulation:
    def Simulate(self, board:bd.Board, currentPlayer, policy: str = "random",) -> float:  #2
        auxBoard = copy.deepcopy(board)
        gameEnded = False

        playerWon = 0
        playerCheck = 1 if currentPlayer == board.P1 else 2
        while not gameEnded:
            # play current player turn
            choice = self.ChooseMove(auxBoard.CurrentPlayer,auxBoard,policy)
            # switch players at turn
            
            extra_turn = auxBoard.playMove(choice)
            gameEnded = auxBoard.isOver()
            print(f"sim ended:{auxBoard.gameEnded()}")
            auxBoard.printBoard()
            if not extra_turn:
                print("Passed simulation turn")
                auxBoard.CurrentPlayer = (auxBoard.P2) if (auxBoard.CurrentPlayer == auxBoard.P1) else (auxBoard.P1)
        
        playerWon, _ = auxBoard.gameEnded()
        if playerWon == 0.5:
            return 0.5
        elif playerCheck == playerWon:
            return 1
        else:
            return 0


    def ChooseMove(self,player,board, policy) -> int:  #2
        if policy == "random":
            return self.RandomHeuristic(player,board)
        else:
            return None

    def EvaluateMove(self, board:bd.Board, move: int) -> float:  #2
        auxBoard = copy.deepcopy(board)
        player = auxBoard.P1
        auxBoard.CurrentPlayer = player
        if move >=7 and move <=12:
            player = auxBoard.P2
        auxBoard.playMove(move)

        return f.boardFitness(auxBoard,player)

    def RandomHeuristic(self,player,board:bd.Board):

        availableMoves = board.GetLegalMoves(player)

        return rand.choice(availableMoves)


# 3
class MonteCarlo:
    def __init__(self,player):
        self.currentPlayer = player
        self.Board = copy.deepcopy(player.MyBoard)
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

        rootPlayer= self.Root.PlayerToMove
        
        for _ in range(iterations):
            node = self.Tree.SelectAndExpand(self.Root, rootPlayer, exploration)
            if node is None:
                raise RuntimeError("SelectAndExpand trebuie sa intoarca un nod.")
            # facem o copie ca sa nu modificam tabla
            simulationBoard = node.Board.Clone()
            reward = self.Simulation.Simulate(simulationBoard, rootPlayer, policy = policy)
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
