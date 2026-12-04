
from modules.generative_ai import generate_explanation

topic = "Artificial Intelligence"
level = "Beginner"

print("\nGenerating AI explanation...\n")

answer = generate_explanation(topic, level)

print("AI RESPONSE:")
print("----------------------------")
print(answer)
