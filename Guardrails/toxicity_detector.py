from detoxify import Detoxify

model = Detoxify("original")

def detect_toxicity(text):

    scores = model.predict(text)

    toxic_categories = [
        "toxicity",
        "severe_toxicity",
        "obscene",
        "threat",
        "insult",
        "identity_attack"
    ]

    for category in toxic_categories:

        if scores[category] > 0.3:
            return True, category, scores[category]

    return False, None, 0