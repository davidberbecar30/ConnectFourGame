from game_board.game_board import Board
from random import choice

class MoveStrategy:

    def get_random_move(self, board: Board):
        """
        Determine and return a column index for the next move in a board game. The method primarily
        analyzes the board using a specific strategy, and if no move is determined, it randomly selects
        a valid column for the move. It ensures that moves are chosen from columns that are not already full.

        :param board: The game board to analyze and determine the next move. This parameter
                      contains information about the current state of the game, including the
                      status of each column (e.g., whether it's full or not).
        :type board: Board
        :return: The index of the column chosen for the next move. The column is determined based
                 on the internal analysis, or randomly selected from available columns if
                 analysis doesn't yield a result.
        :rtype: int
        """
        col=self.analyse_board(board)
        if col is not None:
            return col
        else:
            col=choice(board.not_full_columns())
            return col

    def analyse_board(self, board: Board):
        """
        Analyze the board for potential winning or blocking moves and return the column index if found.
        :param board:
        :return:
        """
        for col in range(board.columns):
            for row in range(board.rows - 1, 2, -1):
                if board.board[row][col] == board.board[row - 1][col] == board.board[row - 2][col] and board.board[row][col] != ' ' and board.board[row - 3][col] == ' ':
                    return col
                elif board.board[row][col] == board.board[row - 2][col] == board.board[row - 3][col] and board.board[row][col] != ' ' and board.board[row - 1][col] == ' ':
                    return col
                elif board.board[row][col] == board.board[row - 1][col] == board.board[row - 3][col] and board.board[row][col] != ' ' and board.board[row - 2][col] == ' ':
                    return col

        for row in range(board.rows):
            for col in range(board.columns - 3):
                if (board.board[row][col] == board.board[row][col + 1] == board.board[row][col + 2]
                        and board.board[row][col] != ' ' and board.board[row][col + 3] == ' '):
                    return col + 3
                elif (board.board[row][col] == board.board[row][col + 2] == board.board[row][col + 3]
                      and board.board[row][col] != ' ' and board.board[row][col + 1] == ' '):
                    return col + 1
                elif (board.board[row][col] == board.board[row][col + 1] == board.board[row][col + 3]
                      and board.board[row][col] != ' ' and board.board[row][col + 2] == ' '):
                    return col + 2  

        for row in range(board.rows - 3):
            for col in range(board.columns - 3):
                if (board.board[row][col] == board.board[row + 1][col + 1] == board.board[row + 2][col + 2]
                        and board.board[row][col] != ' ' and board.board[row + 3][col + 3] == ' '):
                    return col + 3
                elif (board.board[row][col] == board.board[row + 2][col + 2] == board.board[row + 3][col + 3]
                      and board.board[row][col] != ' ' and board.board[row + 1][col + 1] == ' '):
                    return col + 1
                elif (board.board[row][col] == board.board[row + 1][col + 1] == board.board[row + 3][col + 3]
                      and board.board[row][col] != ' ' and board.board[row + 2][col + 2] == ' '):
                    return col + 2


        return None

from game_board.game_board import Board, MoveSymbol


class MiniMaxStrategy:
    def get_best_move(self, board: Board) -> int:
        """
        Determines the best possible move for the AI based on the current board state
        using the Minimax algorithm. The AI tries to maximize its score by simulating
        all possible moves and evaluating outcomes.

        Analyzes each valid column in the board where moves can still be made.
        Simulates the move, calculates the Minimax score for that move, and undoes
        the move. Repeats this for all valid moves. The function selects the move that
        provides the highest score for the current AI.

        :param board: The game board object representing the current state of
            the game, with information about all moves made and available
            columns for play.
        :return: The index of the column where the AI should make its next move
            to achieve the optimal result.
        :rtype: int
        """
        best_move = -1
        best_score = float('-inf')  # Start with the worst possible score for maximizing

        # Loop through all valid columns
        for col in board.not_full_columns():
            board.move(MoveSymbol.O, col)  # Simulate AI's move
            score = self.minimax(board, depth=0, maximizingPlayer=False)
            board.undo_move(col)  # Undo the move to restore the board state

            # Update the best move if the score is better
            if score > best_score:
                best_score = score
                best_move = col

        return best_move

    def minimax(self, board: Board, depth: int, maximizingPlayer: bool) -> int:
        """
        Implements the minimax algorithm with depth optimization and blocking logic.
        """
        MAX_WIN_SCORE = 100000
        MIN_WIN_SCORE = -100000
        MAX_DEPTH = 4


        if board.check_for_win():
            return MAX_WIN_SCORE if not maximizingPlayer else MIN_WIN_SCORE
        if depth == MAX_DEPTH:
            return self.evaluate(board)

        if maximizingPlayer:
            best_score = float('-inf')
            for col in board.not_full_columns():
                board.move(MoveSymbol.O, col)
                score = self.minimax(board, depth + 1, maximizingPlayer=False)
                board.undo_move(col)
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = float('inf')
            for col in board.not_full_columns():
                board.move(MoveSymbol.X, col)
                if board.check_for_win():
                    board.undo_move(col)
                    return MIN_WIN_SCORE
                score = self.minimax(board, depth + 1, maximizingPlayer=True)
                board.undo_move(col)  # Undo the simulated move
                best_score = min(best_score, score)  # Minimizing player takes the worst score
            return best_score

    def evaluate(self, board: Board) -> int:
        """
        Evaluates the board for both players to prioritize winning and blocking moves.
        """
        score = 0

        # Check rows, columns, diagonals, and count three-in-a-rows and similar patterns
        for row in range(board.rows):
            for col in range(board.columns):
                if col <= board.columns - 4:  # Check horizontal sequences
                    score += self.score_sequence(board, row, col, 0, 1)
                if row <= board.rows - 4:  # Check vertical sequences
                    score += self.score_sequence(board, row, col, 1, 0)
                if row <= board.rows - 4 and col <= board.columns - 4:  # Check diagonal /
                    score += self.score_sequence(board, row, col, 1, 1)
                if row >= 3 and col <= board.columns - 4:  # Check diagonal \
                    score += self.score_sequence(board, row, col, -1, 1)

        return score

    def score_sequence(self, board: Board, row: int, col: int, delta_row: int, delta_col: int) -> int:
        """
        Evaluates a sequence of 4 positions using row/column deltas.
        """
        sequence = [board.board[row + i * delta_row][col + i * delta_col] for i in range(4)]

        # Winning and blocking logic
        if sequence.count('O') == 4:
            return 100000  # Maximizing player wins
        if sequence.count('X') == 4:
            return -100000  # Minimizing player wins
        if sequence.count('O') == 3 and sequence.count(' ') == 1:
            return 100  # Maximizing player close to win
        if sequence.count('X') == 3 and sequence.count(' ') == 1:
            return -100  # Minimizing player close to win (block it)

        # Prioritize patterns that could form winning sequences in the future
        if sequence.count('O') == 2 and sequence.count(' ') == 2:
            return 10  # Double threats for maximizing
        if sequence.count('X') == 2 and sequence.count(' ') == 2:
            return -10  # Penalize letting minimizing player gain advantage

        return 0
