
import ollama


def generate_explanation(topic, level):

    prompt = f"""
    Act as an experienced and friendly Computer Science teacher.

    Explain the topic: {topic}

    Student level: {level}

    Follow these instructions:
    1. Start with a simple definition.
    2. Explain the concept in easy English.
    3. Give two real-world examples.
    4. Explain how it works step by step.
    5. End with a short summary.

    Avoid complicated technical words.
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content
