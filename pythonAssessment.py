import re
from collections import Counter


def _extract_words(text):
    """Extract word tokens excluding punctuation and special characters."""
    if not isinstance(text, str) or not text.strip():
        return []
    return re.findall(r"[A-Za-z0-9]+", text)


def count_specific_word(text, search_word):
    """Count occurrences of search_word in text (case-insensitive word match)."""
    if not isinstance(text, str) or not isinstance(search_word, str):
        return 0
    cleaned_target = search_word.strip().lower()
    if not cleaned_target:
        return 0
    words = [w.lower() for w in _extract_words(text)]
    count = 0
    for word in words:
        if word == cleaned_target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word in text, or None if empty/no words."""
    if not isinstance(text, str) or not text.strip():
        return None
    words = [w.lower() for w in _extract_words(text)]
    if not words:
        return None
    counts = Counter(words)
    most_common_word, _ = counts.most_common(1)[0]
    return most_common_word


def calculate_average_word_length(text):
    """Return average word length (excluding punctuation/special chars) as float; 0 if empty."""
    if not isinstance(text, str) or not text.strip():
        return 0
    words = _extract_words(text)
    if not words:
        return 0
    total_chars = 0
    for word in words:
        total_chars += len(word)
    return float(total_chars / len(words))


def count_paragraphs(text):
    """Count paragraphs separated by empty lines; empty string returns 1."""
    if not isinstance(text, str) or not text.strip():
        return 1
    blocks = re.split(r"\n\s*\n+", text.strip())
    paragraphs = [block for block in blocks if block.strip()]
    if not paragraphs:
        return 1
    return len(paragraphs)


def count_sentences(text):
    """Count sentences split by ., !, or ?; empty string returns 1."""
    if not isinstance(text, str) or not text.strip():
        return 1
    parts = re.split(r"[.!?]+", text.strip())
    sentences = []
    for part in parts:
        if part.strip():
            sentences.append(part.strip())
    if not sentences:
        return 1
    return len(sentences)


def load_article(filepath="news_article.txt"):
    """Load article text from a file if present, otherwise return sample text."""
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return (
            "Technology startups are reshaping how teams analyze news.\n\n"
            "Natural language processing helps extract insights quickly! "
            "Are automated tools improving editorial research?"
        )


def main():
    article_text = load_article("news_article.txt")

    while True:
        print("\n=== News Article NLP Analyzer ===")
        print("1. Count Specific Word")
        print("2. Identify Most Common Word")
        print("3. Calculate Average Word Length")
        print("4. Count Paragraphs")
        print("5. Count Sentences")
        print("6. Run Full Analysis")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            target = input("Enter the word to search for: ").strip()
            total = count_specific_word(article_text, target)
            print(f"Occurrences of '{target}': {total}")
        elif choice == "2":
            common = identify_most_common_word(article_text)
            print(f"Most common word: {common}")
        elif choice == "3":
            avg_len = calculate_average_word_length(article_text)
            print(f"Average word length: {avg_len}")
        elif choice == "4":
            para_count = count_paragraphs(article_text)
            print(f"Number of paragraphs: {para_count}")
        elif choice == "5":
            sent_count = count_sentences(article_text)
            print(f"Number of sentences: {sent_count}")
        elif choice == "6":
            print(f"Most common word: {identify_most_common_word(article_text)}")
            print(f"Average word length: {calculate_average_word_length(article_text)}")
            print(f"Number of paragraphs: {count_paragraphs(article_text)}")
            print(f"Number of sentences: {count_sentences(article_text)}")
        elif choice == "7":
            print("Exiting analyzer...")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
