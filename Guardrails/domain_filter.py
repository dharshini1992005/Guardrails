ALLOWED_KEYWORDS = [
    "ai",
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "python",
    "java",
    "programming",
    "coding",
    "cybersecurity",
    "data science",
    "database",
    "sql",
    "gen ai",
    "llm",
    "neural network",
    "computer science"
]


def is_allowed_domain(text):

    text = text.lower()

    for keyword in ALLOWED_KEYWORDS:

        if keyword in text:
            return True

    return False