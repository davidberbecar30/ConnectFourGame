import string
from game.game_propreties import PlayGame
from game_board.game_board import MoveError
from strategies.basic_strategy import MiniMaxStrategy


class UI:
    def __init__(self, strategy=None):
        self.__strategy = strategy
        self.__game = PlayGame(self.__strategy)

    def humans_turn(self):
        print(self.__game.board)
        while True:
            try:
                move = input("Where to move -> ").strip()
                if not move:
                    print("Input cannot be empty. Please choose a column.")
                    continue
                elif move.lower() == "ex":
                    return False
                col = ord(move.upper()) - ord('A')
                self.__game.human_move(col)
                return True
            except MoveError as me:
                print(me)

    def computer_turn(self):
        try:
            col = self.__strategy.get_random_move(self.__game.board)
            self.__game.computer_move(col)
            print(f"Computer moved at {string.ascii_uppercase[col]}")
        except MoveError as me:
            print(f"Computer failed to make a move: {me}")

    def computer_turn_minimax(self):
        try:
            col = self.__strategy.get_best_move(self.__game.board)
            self.__game.computer_move(col)
            print(f"Computer moved at {string.ascii_uppercase[col]}")
        except MoveError as me:
            print(f"Computer failed to make a move: {me}")

    def start(self):
        player = 0
        while True:
            if player % 2 == 0:
                if not self.humans_turn():
                    break
            else:
                self.computer_turn_minimax()
            if self.__game.board.check_for_win():
                print(self.__game.board)
                print(f"Player {player % 2} wins")
                break
            player += 1

if __name__ == "__main__":
    ui = UI(MiniMaxStrategy())
    ui.start()