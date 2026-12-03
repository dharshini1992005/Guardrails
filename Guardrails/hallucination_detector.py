UNCERTAIN_PHRASES = [
    "i think",
    "maybe",
    "possibly",
    "might be",
    "could be",
    "i'm not sure",
    "uncertain",
    "approximately"
]

def detect_hallucination(response):

    response = response.lower()

    for phrase in UNCERTAIN_PHRASES:

        if phrase in response:

            return True, phrase

    return False, None