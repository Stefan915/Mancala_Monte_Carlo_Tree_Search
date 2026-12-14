import Board as B

def boardFitness(board:B.Board,player):
    score = 0
    myHole = 0
    otherHole = 0
    myPieces=0
    otherPieces=0
    captures = 0
    extraMoves = 0
    extraPosibilities = 0
    if board.P2 == player:
        for i in range(0,6):
            otherPieces += board.holes[i]
        for i in range(7,13):
            if board.holes[i]>0:
                extraPosibilities = extraPosibilities + 1
                myPieces = myPieces + board.holes[i]
                newIdx = board.simulatePieceMove(i,board.P2)
                if newIdx == 13:
                    extraMoves = extraMoves +1
                elif board.holes[newIdx] == 0 and newIdx>=7 and newIdx <=12:
                    captures = captures +1

        myHole=13
        otherHole=6
    else:
        for i in range(0,6):
            if board.holes[i]>0:
                extraPosibilities = extraPosibilities + 1
                myPieces = myPieces + board.holes[i]
                newIdx = board.simulatePieceMove(i,board.P1)
                if newIdx == 6:
                    extraMoves = extraMoves +1
                elif board.holes[newIdx] == 0 and newIdx>=0 and newIdx <=5:
                    captures = captures +1

        for i in range(7,13):
            otherPieces +=board.holes[i]

        myHole=6
        otherHole=13

    # cate puncte am
    score += board.holes[myHole] * 16
    # cate puncte am peste inamic
    score += (board.holes[myHole] - board.holes[otherHole]) * 22.5
    # cate piese am pe partea mea
    score += myPieces * 4
    # cate piese am pe partea mea fata de inamic
    score += (myPieces - otherPieces) * 0.5
    # oportunitati capturare
    score += captures * 7.5
    # mutari extra
    score += extraMoves * 12.5
    # posibilitati 
    score += extraPosibilities * 2
    return score