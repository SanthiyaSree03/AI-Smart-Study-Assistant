
from modules.ai_tutor import get_tutor_response

conversation_history = []

print("AI STUDY TUTOR")
print("Type 'exit' to stop the conversation.")
print("--------------------------------------")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Tutor: Happy learning! Goodbye.")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    answer = get_tutor_response(
        question,
        conversation_history
    )

    print("\nTutor:")
    print(answer)

    # Save the current conversation
    conversation_history.append({
        "role": "user",
        "content": question
    })

    conversation_history.append({
        "role": "assistant",
        "content": answer
    })
