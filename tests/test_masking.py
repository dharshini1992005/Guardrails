from Guardrails.pii_detector import mask_pii

text = """
My email is test@gmail.com
My phone number is 9876543210
"""

masked_text = mask_pii(text)

print(masked_text)