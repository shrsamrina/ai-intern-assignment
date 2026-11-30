
import json
import re
from collections import Counter
from pathlib import Path
from nltk.stem import PorterStemmer
stemmer = PorterStemmer()


DATA_DIR = Path(__file__).resolve().parent / "data"

STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my",
    "to", "from", "or", "can", "how", "what",
    "after", "a", "an", "in", "of", "for",
    "it", "are", "with", "be", "many"
}


def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ids = set()

    for ticket in tickets:
        ticket_id = ticket["ticket_id"]

        # Keeping only the first occurrence of each ticket
        if ticket_id in seen_ids:
            continue

        seen_ids.add(ticket_id)

        query = ticket.get("query")

        # Skiping tickets that have no useful query
        if not isinstance(query, str) or not query.strip():
            continue

        # For removing HTML tags and extra whitespace
        query = re.sub(r"<[^>]+>", " ", query)
        query = " ".join(query.split())

        if not query:
            continue

        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


def preprocess_text(text):
    text = text.lower()

    # Extracting words without punctuation or special characters
    words = re.findall(r"[a-z0-9]+", text)

    tokens = []

    for word in words:
        if word not in STOP_WORDS:
            tokens.append(stemmer.stem(word))

    return tokens


def analyze_tickets(cleaned_tickets):
    category_counts = Counter()
    keyword_counts = Counter()

    for ticket in cleaned_tickets:
        category_counts[ticket["category"]] += 1

        tokens = preprocess_text(ticket["query"])
        ticket["tokens"] = tokens

        keyword_counts.update(tokens)

    print("Valid tickets:", len(cleaned_tickets))

    print("\nTickets per category:")
    for category, count in category_counts.items():
        print(f"{category}: {count}")

    print("\nTop 5 keywords:")
    for keyword, count in keyword_counts.most_common(5):
        print(f"{keyword}: {count}")

    output_path = DATA_DIR / "cleaned_tickets.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(cleaned_tickets, file, indent=4)

    print("\nCleaned tickets saved successfully.")


def main():
    input_path = DATA_DIR / "support_tickets.json"

    with open(input_path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    print("Total original tickets:", len(tickets))

    cleaned_tickets = clean_tickets(tickets)
    analyze_tickets(cleaned_tickets)


if __name__ == "__main__":
    main()
