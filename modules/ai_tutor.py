
import ollama


def get_tutor_response(question, conversation_history):

    system_prompt = """
    You are a friendly and experienced Computer Science teacher.

    Your job is to help college students understand academic concepts.

    Follow these rules:

    1. Explain concepts using simple English.
    2. Start with a clear definition.
    3. Use real-world examples whenever possible.
    4. Explain difficult topics step by step.
    5. Keep answers well organized with headings and bullet points.
    6. If a student asks a follow-up question, use the previous conversation.
    7. Be patient, friendly and encouraging.
    8. If a question is unrelated to studies, politely guide the student
       back to academic learning.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(conversation_history)

    messages.append({
        "role": "user",
        "content": question
    })

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=messages
    )

    return response.message.content
