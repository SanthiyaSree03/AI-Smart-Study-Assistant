from modules.ai_tutor import get_tutor_response, reset_tutor

print("AI STUDY TUTOR")
print("Type 'exit' to stop the conversation.")
print("--------------------------------------")

history = []
reset_tutor()

while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    answer = get_tutor_response(question, history)
    print(f"\nTutor:\n{answer}")

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})