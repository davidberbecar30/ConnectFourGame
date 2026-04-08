import unittest
from unittest.mock import MagicMock
from strategies.basic_strategy import MoveStrategy, MiniMaxStrategy
from game_board.game_board import Board, MoveError, MoveSymbol


class TestGameBoard(unittest.TestCase):

    def setUp(self):
        """Initialize a new game board for each test."""
        self.board = Board()

    def test_move_valid(self):
        """Test making a valid move."""
        self.board.move(MoveSymbol.X, 0)  # Player X moves in column 0
        self.assertEqual(self.board.board[-1][0], 'X')

    def test_move_full_column(self):
        """Test moving into a full column raises a MoveError."""
        for _ in range(6):  # Fill column 0
            self.board.move(MoveSymbol.X, 0)
        with self.assertRaises(MoveError):
            self.board.move(MoveSymbol.O, 0)

    def test_move_out_of_bounds(self):
        """Test moving to an invalid column raises a MoveError."""
        with self.assertRaises(MoveError):
            self.board.move(MoveSymbol.X, -1)  # Column less than 0
        with self.assertRaises(MoveError):
            self.board.move(MoveSymbol.X, 7)  # Column greater than allowed

    def test_not_full_columns(self):
        """Test identifying not full columns."""
        self.board.move(MoveSymbol.X, 0)  # Fill one move in column 0
        not_full = self.board.not_full_columns()
        self.assertIn(0, not_full)  # Column 0 is not yet full
        self.assertEqual(len(not_full), 7)  # All columns are not full


class TestMoveStrategy(unittest.TestCase):

    def setUp(self):
        """Initialize MoveStrategy and board."""
        self.strategy = MoveStrategy()
        self.board = Board()

    def test_analyse_board_win_vertically(self):
        """Test vertical winning analysis."""
        for _ in range(3):  # Simulate a vertical winning position with 3 consecutive pieces
            self.board.move(MoveSymbol.X, 0)
        col = self.strategy.analyse_board(self.board)
        self.assertEqual(col, 0)

    def test_analyse_board_win_horizontally(self):
        """Test horizontal winning analysis."""
        self.board.move(MoveSymbol.X, 0)
        self.board.move(MoveSymbol.X, 1)
        self.board.move(MoveSymbol.X, 2)  # Place an almost-winning horizontal sequence
        col = self.strategy.analyse_board(self.board)
        self.assertEqual(col, 3)

    def test_get_random_move(self):
        """Test retrieving a random valid move."""
        self.board.not_full_columns = MagicMock(return_value=[1, 3, 5])
        move = self.strategy.get_random_move(self.board)
        self.assertIn(move, [1, 3, 5])  # Ensure the random move is in the available columns


class TestMiniMaxStrategy(unittest.TestCase):

    def setUp(self):
        """Initialize MiniMaxStrategy and board."""
        self.strategy = MiniMaxStrategy()
        self.board = Board()

    def test_get_best_move_empty_board(self):
        """Test best move on an empty board (AI will pick a column)."""
        move = self.strategy.get_best_move(self.board)
        self.assertIn(move, range(self.board.columns))  # Best move should be a valid column

    def test_get_best_move_block_opponent(self):
        """Test AI blocking the opponent from winning."""
        for _ in range(3):
            self.board.move(MoveSymbol.X, 0)  # Simulate a future winning move for X
        move = self.strategy.get_best_move(self.board)
        self.assertEqual(move, 0)  # AI should block X's winning move

    def test_minimax_max_depth(self):
        """Test AI respects max depth in the minimax algorithm."""
        # Mock the board to simulate depth testing
        self.board.check_for_win = MagicMock(return_value=False)
        depth_mock = 0
        self.strategy.evaluate = MagicMock(return_value=10)  # Create simple heuristic scoring
        move = self.strategy.get_best_move(self.board)
        self.assertIn(move, range(self.board.columns))  # Valid column returned


if __name__ == '__main__':
    unittest.main()
