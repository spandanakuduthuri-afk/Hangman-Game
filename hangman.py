import random

# List of words
words = ["python", "computer", "developer", "programming", "internship"]

# Randomly choose a word
word = random.choice(words)

# Variables
guessed_letters = []
attempts = 6
display_word = ["_"] * len(word)

print("🎮 Welcome to Hangman Game!")

# Game loop
while attempts > 0 and "_" in display_word:

    print("\nWord:", " ".join(display_word))
    print("Attempts Left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("✅ Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    # Wrong guess
    else:
        print("❌ Wrong Guess!")
        attempts -= 1

# Result
if "_" not in display_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n😢 Game Over! The word was:", word)