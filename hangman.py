import random

words = ["apple", "tiger", "house", "chair", "plant"]

word = random.choice(words)
guessed = ""
wrong = 0

print("Welcome to Hangman Game!")

while wrong < 6:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("Congratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")
        continue

    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed += guess
        print("Correct guess!")
    else:
        guessed += guess
        wrong += 1
        print("Wrong guess!")
        print("Attempts left:", 6 - wrong)

if wrong == 6:
    print("\nGame Over!")
    print("Correct word was:", word)