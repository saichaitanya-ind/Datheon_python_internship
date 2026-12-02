
import json
import re

# Load FAQ data
try:
    with open("faqs.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("Error: faqs.json was not found.")
    raise SystemExit
except json.JSONDecodeError:
    print("Error: faqs.json contains invalid JSON.")
    raise SystemExit

STOP_WORDS = {
    "what", "are", "your", "how", "do", "i", "my",
    "when", "will", "the", "a", "an", "is", "to",
    "of", "can", "you", "me", "in", "for", "and",
    "on", "from", "please", "does", "should", "include"
}


def tokenize(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return {word for word in words if word not in STOP_WORDS}


def find_answer(user_input):
    user_words = tokenize(user_input)

    if not user_words:
        return None

    best_faq = None
    best_ratio = 0

    for faq in data.get("faqs", []):
        question_words = tokenize(faq.get("question", ""))

        if not question_words:
            continue

        common_words = user_words & question_words
        score = len(common_words)
        ratio = score / len(question_words)

        if ratio > best_ratio:
            best_ratio = ratio
            best_faq = faq

    # Require a reasonable match
    if best_faq and best_ratio >= 0.30:
        return best_faq.get("answer")

    return None


print("Bot: Welcome to student support!")
print("Bot: Ask a question or type 'bye' to exit.")

while True:
    user_input = input("You: ").strip()

    if not user_input:
        print("Bot: Please enter a question.")
        continue

    if re.fullmatch(r"(bye|exit|quit)", user_input, re.IGNORECASE):
        print("Bot: Thank you for contacting us. Goodbye!")
        break

    # Match greetings
    greeting_pattern = r"\b(" + "|".join(
        re.escape(greeting)
        for greeting in data.get("greetings", [])
    ) + r")\b"

    if re.search(greeting_pattern, user_input, re.IGNORECASE):
        print("Bot: Hello! How can I help you?")
        continue

    answer = find_answer(user_input)

    if answer:
        print("Bot:", answer)
    else:
        print("Bot: Sorry, I couldn't find a matching answer. Please rephrase your question.")
