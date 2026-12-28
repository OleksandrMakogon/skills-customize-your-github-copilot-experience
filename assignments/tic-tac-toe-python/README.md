# 📘 Assignment: Tic-Tac-Toe with Python

## 🎯 Objective

Build a two-player Tic-Tac-Toe game using a 2D list to represent the board. Practice validating moves and checking rows, columns, and diagonals to determine the game's outcome.

## 📝 Tasks

### 🛠️ Create and Display the Board

#### Description
Create a 3×3 board and display it clearly so players can see the available spaces.

#### Requirements
Completed program should:

- Represent the board as a 2D list with three rows and three columns.
- Initialize every cell as empty.
- Display the board after each turn, with row and column positions players can use to choose a cell.

### 🛠️ Take Turns and Validate Moves

#### Description
Let two players take turns placing their marks on the board. Reject invalid or occupied positions without changing the board or switching players.

#### Requirements
Completed program should:

- Alternate between players using `X` and `O`.
- Ask the current player to choose a row and column.
- Accept only positions within the 3×3 board.
- Reject a move if its cell is already occupied.
- Keep the same player's turn after an invalid move.

### 🛠️ Detect a Win or Draw

#### Description
After each valid move, check whether the current player has won or whether the board is full.

#### Requirements
Completed program should:

- Detect three matching marks in any row, column, or diagonal.
- Announce the winning player and stop the game when there is a winner.
- Announce a draw if all cells are filled and neither player has won.
- Continue play only while there is no winner and the board is not full.
