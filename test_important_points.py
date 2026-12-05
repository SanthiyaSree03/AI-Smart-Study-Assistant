
from modules.text_analyzer import extract_important_points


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

print("\nIMPORTANT POINTS EXTRACTION TEST")
print("------------------------------------")

points = extract_important_points(study_material)

print("\nIMPORTANT POINTS:")
print("------------------------------------")
print(points)
