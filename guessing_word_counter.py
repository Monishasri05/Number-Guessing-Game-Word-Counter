import random

# Number Guessing Game
def guessing_game():
    print("\n--- Number Guessing Game ---")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Guess a number (1-100): "))
        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print("Correct Guess!")
            print("Attempts:", attempts)
            print("Your Score:", score)
            break


# Word Counter
def word_counter():
    print("\n--- Word Counter ---")

    filename = input("Enter text file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read().lower()

        words = text.split()
        frequency = {}

        for word in words:
            word = word.strip(".,!?;:\"'()[]{}")
            if word:
                frequency[word] = frequency.get(word, 0) + 1

        print("Total Words:", len(words))

        if not frequency:
            print("The file is empty.")
        else:
            print("Most Common Words:")
            sorted_words = sorted(
                frequency.items(),
                key=lambda x: x[1],
                reverse=True
            )

            for word, count in sorted_words[:5]:
                print(word, ":", count)

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:
    print("\n===== MAIN MENU =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
