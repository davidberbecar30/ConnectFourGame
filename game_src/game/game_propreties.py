from game_board.game_board import Board, MoveError
from game_board.game_board import MoveSymbol

class PlayGame:
    def __init__(self,strategy):
        self.__strategy=strategy
        self.board=Board()

    def computer_move(self,col):
        self.board.move(MoveSymbol.O,col)

    def human_move(self,col:int):
        self.board.move(MoveSymbol.X,col)


