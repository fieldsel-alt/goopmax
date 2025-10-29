import csv
import random

def generate_phrases(input_file: str, num_phrases: int = 5) -> None:
    """
    Reads the processed names CSV (each row = words of a name)
    and generates random "pun" phrases.
    """
    names_words = []

    # Read the processed CSV
    with open(input_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if row:  # skip empty rows
                names_words.append(row)

    if not names_words:
        print("No names found in processed CSV.")
        return

    # Generate phrases
    for _ in range(num_phrases):
        fun = random.choice(names_words)       # pick a single name
        pun = random.sample(fun, 3)            # pick 3 unique words
        print(f"She {pun[0]} on my {pun[1]} 'till I {pun[2]}")

# Example usage
if __name__ == "__main__":
    generate_phrases("processed_names.csv", num_phrases=5)

