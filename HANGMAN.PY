import random

# Hangman Program

words = ("python", "computer", "programming", "keyboard", "developer")

hangman_art = {
    0: ("   ", "   ", "   "),
    1: (" o ", "   ", "   "),
    2: (" o ", " | ", "   "),
    3: (" o ", "/| ", "   "),
    4: (" o ", "/|\\", "   "),
    5: (" o ", "/|\\", "/  "),
    6: (" o ", "/|\\", "/ \\")
}


def display_hangman(wrong_guesses):
    print("----------")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("----------")


def display_word(word, guessed_letters):
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def main():
    answer = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    max_guesses = 6

    print("===== HANGMAN GAME =====")

    while wrong_guesses < max_guesses:
        display_hangman(wrong_guesses)
        print("Word:", display_word(answer, guessed_letters))
        print("Guessed letters:", sorted(guessed_letters))

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

        if all(letter in guessed_letters for letter in answer):
            display_hangman(wrong_guesses)
            print("Word:", answer)
            print("Congratulations! You won!")
            return

    display_hangman(wrong_guesses)
    print("You lost!")
    print("The word was:", answer)


if __name__ == "__main__":
    main()
