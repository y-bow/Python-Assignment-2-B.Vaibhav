## Done by : 

B. Vaibhav  
PRN: 250200442

## Assignment

Problem Set 2: Hangman Game
- Time spent: 2.5 Days
- Dates: April 16-18, 2026

# Hangman Game

A Python implementation of the classic Hangman word-guessing game with two variants: standard Hangman and Hangman with Hints.

## Features

### Standard Hangman (`hangman()`)
- Classic Hangman gameplay
- 6 guesses to find the secret word
- 3 warnings for invalid inputs or repeated guesses
- Immediate feedback on each guess
- Score calculation based on remaining guesses and unique letters

### Hangman with Hints (`hangman_with_hints()`)
- All features of standard Hangman
- **Hint system**: Type `*` to see all possible matching words
- **Penalty system**: 
  - Wrong vowel guess = 2 guesses lost
  - Wrong consonant guess = 1 guess lost
- Strategic gameplay with additional difficulty

## Game Rules

1. **Starting**: Player begins with 6 guesses and 3 warnings
2. **Guessing**: Enter one letter per turn
3. **Valid Input**: Only alphabetic characters are accepted
   - Invalid characters or repeated guesses consume warnings first, then guesses
4. **Feedback**: Immediate feedback on correct/incorrect guesses
5. **Word Display**: Partially guessed word shown after each turn
6. **Win Condition**: Guess all letters before running out of guesses
7. **Lose Condition**: Run out of guesses before completing the word

### Hangman with Hints Only:
- Type `*` to reveal all possible matching words from the dictionary
- This doesn't cost a guess or warning

## Installation

### Requirements
- Python 3.x

### Setup
1. Clone or download this repository
2. Ensure `words.txt` is in the same directory as `hangman.py`
3. Run the game:
   ```bash
   python hangman.py
   ```

## Usage

### Run the Game
```bash
python hangman.py
```

### Switch Between Variants
Edit the `if __name__ == "__main__":` section at the bottom of `hangman.py`:

**For standard Hangman:**
```python
secret_word = choose_word(wordlist)
hangman(secret_word)
```

**For Hangman with Hints:**
```python
secret_word = choose_word(wordlist)
hangman_with_hints(secret_word)
```

## File Structure

```
hangman.py          # Main game file with all game logic
words.txt           # Dictionary file (55,900 words)
README.md           # This file
```

## Functions

### Helper Functions
- **`load_words()`**: Loads word list from file
- **`choose_word(wordlist)`**: Randomly selects a secret word

### Game Logic Functions
- **`is_word_guessed(secret_word, letters_guessed)`**: Checks if all letters are guessed
- **`get_guessed_word(secret_word, letters_guessed)`**: Returns partially revealed word
- **`get_available_letters(letters_guessed)`**: Returns letters not yet guessed

### Hint System Functions
- **`match_with_gaps(my_word, other_word)`**: Matches pattern with underscores to possible words
- **`show_possible_matches(my_word)`**: Displays all words matching current pattern

### Game Functions
- **`hangman(secret_word)`**: Runs standard Hangman game
- **`hangman_with_hints(secret_word)`**: Runs Hangman with hint feature

## Example Gameplay

```
Welcome to the game Hangman!
I am thinking of a word that is 6 letters long.
You have 3 warnings left.

You have 6 guesses left.
Available letters: abcdefghijklmnopqrstuvwxyz
Please guess a letter: e
Good guess: _ _ _ _ _ e

You have 6 guesses left.
Available letters: abcdfghijklmnopqrstuvwxyz
Please guess a letter: a
Good guess: a _ _ _ _ e

...
You won!
Your total score for this game is: 24
```

## Technical Details

### Word List
- Dictionary file contains 55,900 valid English words
- All lowercase letters

### Scoring
- Score = (Remaining Guesses) × (Number of Unique Letters in Word)
- Higher score = Better performance

### Warnings System
- 3 warnings to start
- Consume warnings before losing guesses
- Invalid input or repeated letters cost warnings first

## Notes

- This is an assignment submission for educational purposes
- Game uses Python standard library only (no external dependencies)
- Compatible with Python 3.x
