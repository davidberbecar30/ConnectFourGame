import string
from enum import EnumMeta
from texttable import Texttable

class MoveError(Exception):
    pass

class MoveSymbol(EnumMeta):
    X=0
    O=1

class Board:
    def __init__(self,cols:int=7,rows:int=6):
        self.columns=cols
        self.rows=rows
        self.board=[[' ' for _ in range(cols)] for _ in range(rows)]

    def move(self,sym:MoveSymbol, col:int):
        """
        Make a move on the board
        :param sym:
        :param col:
        :return:
        """
        if not (0<=col<self.columns):
            raise MoveError(f"Move out of bounds -> {col}")

        if self.board[0][col]!=' ':
            raise MoveError(f"Column {col} is full")

        for i in range(self.rows-1,-1,-1):
            if self.board[i][col]==' ':
                if sym==MoveSymbol.X:
                    self.board[i][col]='X'
                else:
                    self.board[i][col]='O'
                break

    def not_full_columns(self):
        """
        Return the columns that are not full
        :return: a list of columns that are not full
        """
        empty_cols=[]
        for i in range(self.columns):
            ok=False
            for j in range(self.rows):
                if self.board[j][i]==' ':
                    ok=True
                    break
            if ok:
                empty_cols.append(i)
        return empty_cols

    def check_for_win(self):
        """
        Determines if there is a winning condition on the game board. The method scans
        the game board for four consecutive identical non-empty tokens in rows,
        columns, or diagonally (both descending and ascending directions). This method
        returns True if a winning condition is found, otherwise False.

        :return: True if a winning condition is detected, otherwise False
        :rtype: bool
        """
        for i in range(self.rows):
            for j in range(self.columns):
                if j <= self.columns - 4:
                    if self.board[i][j] == self.board[i][j + 1] == self.board[i][j + 2] == self.board[i][j + 3] != ' ':
                        return True
                if i <= self.rows - 4:
                    if self.board[i][j] == self.board[i + 1][j] == self.board[i + 2][j] == self.board[i + 3][j] != ' ':
                        return True
                if i <= self.rows - 4 and j <= self.columns - 4:
                    if self.board[i][j] == self.board[i + 1][j + 1] == self.board[i + 2][j + 2] == self.board[i + 3][
                        j + 3] != ' ':
                        return True
                if i >= 3 and j <= self.columns - 4:
                    if self.board[i][j] == self.board[i - 1][j + 1] == self.board[i - 2][j + 2] == self.board[i - 3][
                        j + 3] != ' ':
                        return True
        return False

    def undo_move(self, col: int):
        for row in range(self.rows):
            if self.board[row][col] != ' ':
                self.board[row][col] = ' '
                break


    def __str__(self):
        texttable=Texttable()
        texttable.header(string.ascii_uppercase[:self.columns])

        for i in range(self.rows):
            texttable.add_row(self.board[i])
        return texttable.draw()


# game_board=Board(8,5)
# print(game_board)
# player=0
# while True:
#     try:
#         column=input("Column to move -> ")
#         column=column.lower()
#         if column=="ex":
#             break
#         column=ord(column)-ord('a')
#         if player%2==0:
#             symbol=1
#         else:
#             symbol=0
#         game_board.move(symbol,column)
#         print(game_board)
#         if game_board.check_for_win():
#             print(f"Player {player%2} wins")
#             break
#         player += 1
#     except MoveError as me:
#         print(me)
#         continue
#     except ValueError as ve:
#         print(ve)
#         continue
#     except Exception as e:
#         print(e)
#         break