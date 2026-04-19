# Problem Set 2, hangman.py
# Name: B.Vaibhav
# PRN : 250200442
# Collaborators: -
# Time spent: (2 & 1/2 Days) Starting : 11:25AM April 16 , Ending : 21:41PM April 18.

# Hangman Game

import random
import string

WORDLIST_FILENAME = "words.txt"


def load_words():
    print("Loading word list from file...")
    with open(WORDLIST_FILENAME) as f:
        wordlist = f.readline().split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist



def choose_word(wordlist):
    return random.choice(wordlist)

wordlist = load_words()



def is_word_guessed(secret_word, letters_guessed):
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True



def get_guessed_word(secret_word, letters_guessed):
    result = ""
    for letter in secret_word:
        if letter in letters_guessed:
            result += letter
        else:
            result += "_ "
    return result



def get_available_letters(letters_guessed):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for c in alphabet:
      if c not in letters_guessed:
          result += c
    return result
    
    

def hangman(secret_word):
    guesses = 6
    warnings = 3
    letters_guessed = []
    print("Welcome to the game Hangman")
    print(f"I am thinking of a word which is {len(secret_word)} letters long")
    print(f"You have {warnings} warnings left")
    print("\n")
    while guesses > 0 and not is_word_guessed(secret_word, letters_guessed):
        print(f"You have {guesses} left")
        print(f"Available letters : {get_available_letters(letters_guessed)}")

        guess = input("Please guess a letter: ")
        
        if not guess.isalpha():
            if warnings > 0:
                warnings -= 1
                print(f"That is not a valid letter. You have {warnings} warnings left:", get_guessed_word(secret_word, letters_guessed))
            else:
                guesses -= 1
                print("That is not a valid letter. You have no warnings left so you lose a guess: ", get_guessed_word(secret_word, letters_guessed))
            print("\n")
        
        elif guess in letters_guessed:
            if warnings > 0:
                warnings -= 1
                print(f"You already guessed that letter. You have {warnings} warnings left:", get_guessed_word(secret_word, letters_guessed))
            else:
                guesses -= 1
                print("You already guessed that letter. You have no warnings left so you lose a guess:", get_guessed_word(secret_word, letters_guessed))
            print("\n")
        
        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print("Good guess: ", get_guessed_word(secret_word, letters_guessed))
            else:
                guesses -= 1
                print("That letter is not in my word : ", get_guessed_word(secret_word, letters_guessed))
            print("\n")
    
    if is_word_guessed(secret_word, letters_guessed):
        score = guesses * len(set(secret_word))
        print("You won!")
        print(f"Your total score for this game is: {score} ")
    else:
        print(f"Sorry, you ran out of guesses. The word was: {secret_word}")



def match_with_gaps(my_word, other_word):
    my_word = my_word.replace(' ', '')
    
    if len(my_word) != len(other_word):
        return False
    
    revealed = []
    for c in my_word:
        if c != '_':
            revealed.append(c)
    
    for i in range(len(my_word)):
        if my_word[i] != '_':
            if my_word[i] != other_word[i]:
                return False
        else:
            if other_word[i] in revealed:
                return False
    
    return True



def show_possible_matches(my_word):
    matches = ''
    for word in wordlist:
        if match_with_gaps(my_word, word):
            matches += word + ' '
    
    if matches == '':
        print("No matches found")
    else:
        print(f"Possible word matches are: {matches}")



def hangman_with_hints(secret_word):
    guesses = 6
    warnings = 3
    letters_guessed = []

    print("Welcome to the game Hangman!")
    print(f"I am thinking of a word which is {len(secret_word)} letters long.")
    print(f"You have {warnings} warnings left.")
    print("\n")

    while guesses > 0 and not is_word_guessed(secret_word, letters_guessed):
        print(f"You have {guesses} guesses left.")
        print("Available letters: ", get_available_letters(letters_guessed))

        guess = input("Please guess a letter: ").lower()

        if guess == '*':
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))
            continue

        if not guess.isalpha():
            if warnings > 0:
                warnings -= 1
                print(f"That is not a valid letter. You have {warnings} warnings left:", get_guessed_word(secret_word, letters_guessed))
            else:
                guesses -= 1
                print("That is not a valid letter. You have no warnings left so you lose a guess:", get_guessed_word(secret_word, letters_guessed))

        elif guess in letters_guessed:
            if warnings > 0:
                warnings -= 1
                print(f"You already guessed that letter. You have {warnings} warnings left:", get_guessed_word(secret_word, letters_guessed))
            else:
                guesses -= 1
                print("You already guessed that letter. You have no warnings left so you lose a guess:", get_guessed_word(secret_word, letters_guessed))

        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print("Good guess:", get_guessed_word(secret_word, letters_guessed))
            else:
                if guess in 'aeiou':
                    guesses -= 2
                else:
                    guesses -= 1
                print("That letter is not in the word: ", get_guessed_word(secret_word, letters_guessed))

        print("\n")

    if is_word_guessed(secret_word, letters_guessed):
        score = guesses * len(set(secret_word))
        print("You won!")
        print(f"Your total score for this game is {score}")
    else:
        print(f"Sorry, you ran out of guesses. The word was {secret_word}")



if __name__ == "__main__":
    secret_word = choose_word(wordlist)
    # hangman(secret_word)
    hangman_with_hints(secret_word) #To test out hangman without hints, comment this line and uncomment the above line.