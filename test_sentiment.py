
from modules.text_analyzer import analyze_sentiment


sample_texts = [
    "I love learning Python. It is very interesting!",
    "I hate this subject because it is extremely difficult.",
    "Python is a popular programming language."
]

print("\nSENTIMENT ANALYSIS TEST")
print("-------------------------------")

for text in sample_texts:

    print("\nInput Text:")
    print(text)

    result = analyze_sentiment(text)

    print("\nSentiment Result:")
    print(result)

    print("-------------------------------")
