
from modules.text_analyzer import extract_keywords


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

print("\nKEYWORD EXTRACTION TEST")
print("-------------------------------")

keywords = extract_keywords(study_material)

print("\nEXTRACTED KEYWORDS:")
print("-------------------------------")
print(keywords)
