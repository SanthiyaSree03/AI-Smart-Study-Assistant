
from modules.text_analyzer import summarize_text


study_material = """
Machine Learning is a branch of Artificial Intelligence
that enables computers to learn from data without being
explicitly programmed.

It uses algorithms to identify patterns in data and make
predictions or decisions.

Machine Learning is widely used in email spam detection,
recommendation systems, healthcare, and fraud detection.

The three main types of Machine Learning are supervised
learning, unsupervised learning, and reinforcement learning.
"""

print("\nTEXT SUMMARIZATION TEST")
print("-------------------------------")

summary = summarize_text(study_material)

print("\nGENERATED SUMMARY:")
print("-------------------------------")
print(summary)


def extract_keywords(text):

    prompt = f"""
    You are an expert keyword extraction assistant.

    Read the following study material carefully.

    Extract the 8 most important keywords or phrases.

    Follow these rules:
    1. Select only meaningful words or phrases.
    2. Focus on important academic concepts.
    3. Avoid common words such as is, the, and, are.
    4. Do not repeat keywords.
    5. Return the keywords as a numbered list.
    6. Use simple English only.

    Study Material:
    {text}

    Extracted Keywords:
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.3
        }
    )

    return response.message.content
