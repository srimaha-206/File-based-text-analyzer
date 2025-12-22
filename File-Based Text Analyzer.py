# File-Based Text Analyzer

def analyze_text(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()

        lines = text.split('\n')
        words = text.split()
        characters = len(text)

        word_count = len(words)
        line_count = len(lines)

        # Count word frequency
        frequency = {}
        for word in words:
            word = word.lower().strip(".,!?")
            frequency[word] = frequency.get(word, 0) + 1

        # Top 5 frequent words
        top_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)[:5]

        print("📄 Text Analysis Report")
        print("-----------------------")
        print(f"Lines       : {line_count}")
        print(f"Words       : {word_count}")
        print(f"Characters  : {characters}")
        print("\nTop 5 Frequent Words:")
        for word, count in top_words:
            print(f"{word} : {count}")

    except FileNotFoundError:
        print(" File not found. Please check the file path.")


# Main program
file_path = "sample.txt"   # your text file name
analyze_text(file_path)