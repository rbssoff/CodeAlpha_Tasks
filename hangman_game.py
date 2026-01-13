import random

def hangman_game():
    """
    A text-based Hangman game where the player guesses a word letter by letter.
    """
    # Predefined word list
    words = ["python", "programming", "internship", "developer", "computer", "apple", "tiger", "chair", "laptop", "bottle",
    "battery", "antenna", "network", "quantum", "circuit",
    "algorithm", "microchip", "transistor", "oscillator", "resonance", "spectrum"]

    # Select a random word
    word = random.choice(words).lower()
    word_letters = set(word)
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6

    print("\n🎮 Welcome to Hangman Game! 🎮")
    print(f"The word has {len(word)} letters.")
    print(f"You have {max_incorrect} incorrect guesses allowed.\n")

    # Game loop
    while incorrect_guesses < max_incorrect and word_letters:
        # Display current progress
        display = [letter if letter in guessed_letters else '_' for letter in word]
        print("\nWord: " + ' '.join(display))
        print(f"Guessed letters: {' '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")

        # Get user input
        guess = input("\nGuess a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!")
            continue

        if guess in guessed_letters:
            print("⚠️  You already guessed that letter!")
            continue

        # Process guess
        guessed_letters.add(guess)

        if guess in word_letters:
            word_letters.remove(guess)
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"❌ Sorry, '{guess}' is not in the word.")

    # Game end
    print("\n" + "="*50)
    if not word_letters:
        print(f"🎉 Congratulations! You won! The word was '{word}'.")
    else:
        print(f"💀 Game Over! You ran out of guesses. The word was '{word}'.")
    print("="*50)

# Main execution
if __name__ == "__main__":
    hangman_game()

    # Option to play again
    while input("\nPlay again? (yes/no): ").lower().startswith('y'):
        hangman_game()
