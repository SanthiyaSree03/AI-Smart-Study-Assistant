
from modules.agent_workflow import handle_student_request

print("\nAI STUDY ASSISTANT - AGENT TEST")
print("--------------------------------")

while True:

    request = input("\nEnter your request (or type 'exit'): ")

    if request.lower() == "exit":
        print("Agent: Happy learning! Goodbye.")
        break

    if not request.strip():
        print("Please enter a request.")
        continue

    print("\nAgent is processing your request...\n")

    response = handle_student_request(request)

    print("AGENT RESPONSE")
    print("--------------------------------")
    print(response)
    print("--------------------------------")
