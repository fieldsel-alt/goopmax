import csv
import re

def preprocess_names(input_file: str, output_file: str) -> None:
    """
    Reads a CSV, extracts the 4th column (names),
    replaces '//' with a space, removes other punctuation,
    skips names with fewer than 3 words,
    splits each remaining name into words, and writes to a new CSV.
    """
    processed_names = []

    with open(input_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) > 3:  # ensure 4th column exists
                name_field = row[3]
                # Replace '//' with space
                cleaned = name_field.replace('//', ' ')
                # Remove other punctuation except letters/numbers/spaces
                cleaned = re.sub(r'[^\w\s]', '', cleaned)
                words = cleaned.split()
                if len(words) >= 3:  # only keep names with 3+ words
                    processed_names.append(words)

    # Write processed names to a new CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for words in processed_names:
            writer.writerow(words)

    print(f"Processed {len(processed_names)} names. Output saved to '{output_file}'.")

# Example usage
if __name__ == "__main__":
    preprocess_names("command.csv", "processed_names.csv")

