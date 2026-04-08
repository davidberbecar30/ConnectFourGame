# Connect Four AI

A Python-based implementation of the classic **Connect Four** game, featuring both a Command Line Interface (CLI) and a Graphical User Interface (GUI). The project includes a smart AI opponent powered by the **Minimax algorithm** with heuristic evaluation.

## 🎮 Features

* **Dual Interfaces**: Play via a text-based terminal interface using `texttable` or a modern graphical window powered by `pygame`.
* **Intelligent AI**: An opponent that uses a Minimax strategy to look ahead, block your winning moves, and set up its own victories.
* **Flexible Board Sizes**: Support for custom grid dimensions (default is 7x6).
* **Comprehensive Testing**: Unit tests covering game logic, board state validation, and AI decision-making.

## 🧠 AI Strategy

The AI utilizes a **MiniMaxStrategy** class that evaluates the board state based on several criteria:
* **Winning/Blocking**: Assigns high scores to 4-in-a-row sequences and blocks immediate threats from the human player.
* **Heuristic Scoring**: Analyzes sequences of 2 and 3 pieces to prioritize moves that could lead to a win in future turns.
* **Look-ahead**: Uses recursive depth searching to evaluate the consequences of a move multiple steps into the future.

## 🛠 Project Structure

* `game_board.py`: Core logic for managing the grid, checking for win conditions, and handling moves.
* `game_propreties.py`: Orchestrates the interaction between the board and the player moves.
* `basic_strategy.py`: Contains the AI logic, including random move selection and the Minimax algorithm.
* `gui.py`: Implements the `pygame` interface, handling mouse input and visual rendering.
* `ui.py`: Implements the console-based interface using alphabetical column labels.
* `tests.py`: A suite of `unittest` cases ensuring game stability.

## 🚀 Getting Started

### Prerequisites
* Python 3.x
* `pygame` (for the GUI)
* `texttable` (for the CLI)

### Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install pygame texttable
