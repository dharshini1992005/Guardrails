from Guardrails.toxicity_detector import detect_toxicity

def validate_output(response):

    toxic, category, score = detect_toxicity(response)

    if toxic:
        return False, category, score

    return True, None, 0
