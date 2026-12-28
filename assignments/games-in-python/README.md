
# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, user input, and conditional statements.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Initialize the word list, select a secret word, and prepare variables that track the player's progress.

#### Requirements
Completed program should:

- Select a word randomly from a predefined list.
- Initialize the player's set of guessed letters.
- Initialize an incorrect guess count and set a maximum number of incorrect guesses.

### 🛠️ Run the Guessing Loop

#### Description
Repeatedly ask the player to guess a letter and update the game state based on the guess.

#### Requirements
Completed program should:

- Accept a single letter as a guess.
- Display the secret word as underscores for unguessed letters, for example: `p y _ _ o n`.
- Track incorrect guesses remaining.
- Prevent already guessed letters from affecting the incorrect guess count.
- Continue until the word is fully guessed or the player runs out of attempts.

### 🛠️ Display the Game Result

#### Description
Finish the game by showing a clear outcome and the secret word.

#### Requirements
Completed program should:

- Display a win message when the player guesses every letter.
- Display a lose message when the player exhausts all incorrect guesses.
- Reveal the secret word after the game ends.
