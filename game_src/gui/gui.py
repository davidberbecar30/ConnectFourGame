import pygame
from game.game_propreties import PlayGame
from game_board.game_board import Board, MoveError, MoveSymbol
from strategies.basic_strategy import MiniMaxStrategy


class Gui:
    def __init__(self, board: Board, strategy):
        self.__strategy = strategy
        self.__game = PlayGame(self.__strategy)
        self.__board = board
        self.square_size = 100
        self.width = self.__board.columns * self.square_size
        self.height = (self.__board.rows + 1) * self.square_size
        self.radius = int(self.square_size / 2 - 5)
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.current_player = MoveSymbol.X
        self.human_player = MoveSymbol.X
        self.computer_player = MoveSymbol.O

    def draw_board(self):
        """Draws the game board along with player pieces."""
        # Draw the empty grid
        for col in range(self.__board.columns):
            for row in range(self.__board.rows):
                pygame.draw.rect(self.screen, (0, 0, 255), (
                col * self.square_size, (row + 1) * self.square_size, self.square_size, self.square_size))
                pygame.draw.circle(self.screen, (0, 0, 0), (
                col * self.square_size + self.square_size // 2, (row + 1) * self.square_size + self.square_size // 2),
                                   self.radius)


        for row in range(self.__board.rows):
            for col in range(self.__board.columns):
                if self.__board.board[row][col] == 'X':
                    pygame.draw.circle(self.screen, (255, 0, 0), (col * self.square_size + self.square_size // 2,
                                                                  (row + 1) * self.square_size + self.square_size // 2),self.radius)
                elif self.__board.board[row][col] == 'O':
                    pygame.draw.circle(self.screen, (255, 255, 0), (col * self.square_size + self.square_size // 2, (
                                row + 1) * self.square_size + self.square_size // 2), self.radius)

        pygame.display.update()

    def drop_piece(self, col):
        """Add a piece to the selected column for the current player."""
        try:
            self.__board.move(self.current_player, col)
            self.check_winner()
            self.current_player = MoveSymbol.X if self.current_player == MoveSymbol.O else MoveSymbol.O
        except MoveError as e:
            print(e)

    def get_column_from_mouse(self, x):
        """Get the column number based on the mouse X position."""
        return x // self.square_size

    def check_winner(self):
        """Use the game's logic to check if there's a winner and display a message on the screen."""
        if self.__board.check_for_win():
            self.draw_board()
            pygame.display.update()


            font = pygame.font.Font(None, 74)
            winner_message = "Player X wins!" if self.current_player == MoveSymbol.X else "Player O wins!"
            text = font.render(winner_message, True, (255, 255, 255))
            text_rect = text.get_rect(center=(self.width // 2, self.height // 2))

            self.screen.blit(text, text_rect)
            pygame.display.update()


            pygame.time.wait(500)

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()

    def computer_move(self):
        """Logic for the computer to make its move using a strategy."""
        col = self.__strategy.get_best_move(self.__board)
        self.drop_piece(col)
        self.draw_board()
        pygame.display.update()

        self.check_winner()

    def run(self):
        """Main game loop."""
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.screen.fill((0, 0, 0))
        self.draw_board()

        running_game = True
        while running_game:
            if self.current_player == self.human_player:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running_game = False
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        x_pos = event.pos[0]
                        col = self.get_column_from_mouse(x_pos)
                        self.drop_piece(col)
                        self.draw_board()
                        pygame.display.update()
                        self.check_winner()
            else:
                self.computer_move()

        pygame.quit()


gui = Gui(Board(), MiniMaxStrategy())
gui.run()
