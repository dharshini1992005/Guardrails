import ollama

# Streaming Response
def ask_model_stream(prompt):

    stream = ollama.chat(
        model="ministral-3:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        stream=True
    )

    for chunk in stream:
        yield chunk["message"]["content"]


# Full Response
def ask_model(prompt):

    response = ollama.chat(
        model="ministral-3:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]