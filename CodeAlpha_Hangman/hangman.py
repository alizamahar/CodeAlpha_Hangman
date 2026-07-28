import random

# List of words
words = ["apple", "mango", "grape", "peach", "banana", "orange", "cherry"]

# Computer chooses a random word
secret_word = random.choice(words)

# Create hidden word
display = []

for letter in secret_word:
    display.append("-")

# Number of lives
lives = 6

# Store guessed letters
guessed_letters = []

# Game starts
game_over = False

print("=" * 40)
print("           HANGMAN GAME")
print("=" * 40)
print("Guess the hidden word.")
print("You have", lives, "lives.")
print()

while not game_over:

    print("\nWord:", " ".join(display))
    print("Lives Left:", lives)
    print("Guessed Letters:", " ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    # Check if input is empty
    if guess == "":
        print("Please enter a letter.")
        continue

    # Check if input contains only letters
    if not guess.isalpha():
        print("Please enter only alphabet letters.")
        continue

    # Check if only one letter is entered
    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    # Correct Guess
    if guess in secret_word:

        print("Correct Guess!")

        for position, letter in enumerate(secret_word):
            if letter == guess:
                display[position] = guess

        if "-" not in display:
            print("\nWord:", " ".join(display))
            print("\n🎉 Congratulations! You Win!")
            print("The word was:", secret_word)
            game_over = True

    # Wrong Guess
    else:

        lives -= 1

        print("Wrong Guess!")

        if lives > 0:
            print("Lives Left:", lives)

        if lives == 0:
            print("\n💀 Game Over!")
            print("The word was:", secret_word)
            game_over = True