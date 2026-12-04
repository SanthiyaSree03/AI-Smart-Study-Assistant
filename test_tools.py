
from modules.agent_tools import (
    generate_quiz,
    create_study_plan,
    explain_concept
)

print("\n1. QUIZ GENERATION")
print("-------------------------")
print(generate_quiz("Python", 3))

print("\n2. STUDY PLAN")
print("-------------------------")
print(create_study_plan("Artificial Intelligence", 2))

print("\n3. CONCEPT EXPLANATION")
print("-------------------------")
print(explain_concept("Machine Learning"))
