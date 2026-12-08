import random
import re


def generate_secret_number(low: int = 1, high: int = 100) -> int:
    """Pick one secret integer within the given inclusive range."""
    return random.randint(low, high)


def calculate_score(attempts: int, won: bool, max_attempts: int = 10) -> int:
    """Award higher points for winning in fewer attempts."""
    if not won:
        return 0
    remaining = max(1, max_attempts - attempts + 1)
    return remaining * 10


def prompt_guess(low: int = 1, high: int = 100) -> int:
    """Safely read a valid integer guess within [low, high]."""
    while True:
        raw_guess = input(f"Enter a guess ({low}-{high}): ").strip()
        if not raw_guess:
            print("Guess cannot be empty. Try again.")
            continue
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Please pick a number between {low} and {high}.")
            continue

        return guess


def play_guessing_game(low: int = 1, high: int = 100, max_attempts: int = 10) -> None:
    """Run a single round of the number guessing game with attempts and score."""
    secret_number = generate_secret_number(low, high)
    attempts = 0
    won = False

    print(f"\n--- Number Guessing Game ({low} to {high}) ---")
    print(f"You have {max_attempts} attempts. Good luck!")

    while attempts < max_attempts:
        guess = prompt_guess(low, high)
        attempts += 1

        if guess == secret_number:
            print(f"Correct! You found {secret_number} in {attempts} attempt(s).")
            won = True
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

    score = calculate_score(attempts, won, max_attempts)
    if not won:
        print(f"Out of attempts! The secret number was {secret_number}.")

    print(f"Game Summary -> Attempts used: {attempts}/{max_attempts} | Score: {score}")


def read_text_file(file_path: str) -> str | None:
    """Read a text file safely using a 'with' block; return None if missing."""
    try:
        with open(file_path, "r", encoding="utf-8") as file_handle:
            return file_handle.read()
    except FileNotFoundError:
        print(f"Could not find '{file_path}'. Please check the file name and try again.")
        return None
    except OSError as error:
        print(f"Unable to read '{file_path}': {error}")
        return None


def count_word_frequencies(text: str) -> dict[str, int]:
    """Count word occurrences while ignoring case and punctuation."""
    words = re.findall(r"[a-z0-9']+", text.lower())
    frequencies: dict[str, int] = {}
    for word in words:
        cleaned_word = word.strip("'")
        if cleaned_word:
            frequencies[cleaned_word] = frequencies.get(cleaned_word, 0) + 1
    return frequencies


def analyze_file_words() -> None:
    """Prompt for a file path, analyze word frequencies, and print top results."""
    print("\n--- Text File Word Frequency Analyzer ---")
    file_path = input("Enter the path to a .txt file: ").strip()
    if not file_path:
        print("File path cannot be empty.")
        return

    content = read_text_file(file_path)
    if content is None:
        return

    if not content.strip():
        print("The file is empty—no words to count.")
        return

    frequencies = count_word_frequencies(content)
    if not frequencies:
        print("No valid words found in the file.")
        return

    sorted_words = sorted(frequencies.items(), key=lambda item: (-item[1], item[0]))
    print(f"Total unique words: {len(frequencies)}")
    print("Top words (most frequent first):")
    for word, count in sorted_words[:15]:
        print(f"  {word}: {count}")


def show_menu() -> None:
    """Display the main tool-switching menu."""
    print("\n=== Multi-Tool Menu ===")
    print("1. Number Guessing Game")
    print("2. Word Frequency Analyzer")
    print("Q. Quit")


def main() -> None:
    """Run the main menu loop until the user quits."""
    while True:
        show_menu()
        choice = input("Choose a tool (1, 2, or Q): ").strip().lower()
        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            analyze_file_words()
        elif choice == "q":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or Q.")


if __name__ == "__main__":
    main()
