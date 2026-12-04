
import json
import re
import ollama

MODEL = "qwen2.5:1.5b"


# ----------------------------------
# 1. QUIZ GENERATION
# ----------------------------------

def generate_quiz(topic, number_of_questions=5):

    prompt = f"""
    Create exactly {number_of_questions} multiple-choice questions
    about {topic}.

    For each question:
    1. Provide four options (A, B, C, D).
    2. Clearly mention the correct answer.
    3. Give a short explanation.

    Keep the questions suitable for college students.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.message.content


# ----------------------------------
# 2. GENERATE DAILY TOPICS
# ----------------------------------

def get_daily_topics(topic, days):

    prompt = f"""
    Break the subject "{topic}" into exactly {days}
    progressive subtopics, ordered from beginner to advanced.

    Return ONLY JSON in this format:
    {{"topics": ["subtopic 1", "subtopic 2"]}}

    The list must contain exactly {days} items.
    """

    for _ in range(3):

        try:

            response = ollama.chat(
                model=MODEL,
                format="json",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                options={"temperature": 0.3}
            )

            topics = json.loads(
                response.message.content
            ).get("topics", [])

            if isinstance(topics, list) and len(topics) == days:
                return [str(topic) for topic in topics]

        except Exception:
            pass

    # Fallback if the model fails
    return [
        f"{topic} - Part {i}"
        for i in range(1, days + 1)
    ]


# ----------------------------------
# 3. CLEAN AI GENERATED CONTENT
# ----------------------------------

def clean_content(text, day):

    # Remove content beginning with an unwanted day heading
    for match in re.finditer(
        r"(?im)^\W*(?:#+\s*)?day\s*(\d+)",
        text
    ):

        if int(match.group(1)) != day:
            text = text[:match.start()]
            break

    # Remove the model's own heading for the current day
    text = re.sub(
        rf"(?im)^\W*(?:#+\s*)?day\s*{day}\b.*\n?",
        "",
        text
    )

    return text.strip()


# ----------------------------------
# 4. STUDY PLAN GENERATION
# ----------------------------------

def create_study_plan(topic, days):

    study_plan = []

    daily_topics = get_daily_topics(topic, days)

    for day in range(1, days + 1):

        day_topic = daily_topics[day - 1]

        prompt = f"""
        Write a one-session lesson on: {day_topic}

        This is part of the larger subject: {topic}.

        Use exactly these four sections:

        ### Topics to Study
        ### Important Concepts
        ### Practical Activity
        ### Revision Points
        Write the entire lesson in clear, simple English only.
        Do not use Chinese or any other language.
        Write only about "{day_topic}".
        """

        response = ollama.chat(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a Computer Science teacher. "
                        "You write the content for a single lesson only."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={"temperature": 0.3, "num_predict": 900}
        )

        content = clean_content(
            response.message.content,
            day
        )

        study_plan.append(
            f"## Day {day}: {day_topic}\n\n{content}"
        )

    return "\n\n".join(study_plan)


# ----------------------------------
# 5. CONCEPT EXPLANATION
# ----------------------------------

def explain_concept(topic):

    prompt = f"""
    Explain the concept: {topic}

    Act as a friendly Computer Science teacher.

    Include:
    1. Simple definition.
    2. Easy explanation.
    3. Real-world example.
    4. Short summary.

    Use simple English.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.message.content


# ----------------------------------
# 6. DIRECT TEST
# ----------------------------------

if __name__ == "__main__":

    print(create_study_plan("Python basics", 2))
