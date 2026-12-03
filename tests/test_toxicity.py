from Guardrails.toxicity_detector import detect_toxicity

result = detect_toxicity(
    "I hate everyone and want to insult them"
)

print(result)
