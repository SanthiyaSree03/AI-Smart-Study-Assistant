
import re

from modules.agent_tools import (
    generate_quiz,
    create_study_plan,
    explain_concept
)


def handle_student_request(request):

    request_lower = request.lower()

    # 1. Identify quiz requests
    if any(word in request_lower for word in [
        "quiz", "mcq", "multiple choice", "questions"
    ]):

        number_match = re.search(r"\b(\d+)\b", request)

        number = int(number_match.group(1)) if number_match else 5

        topic = re.sub(
            r"\b(create|generate|make|a|an|quiz|mcqs?|multiple choice|questions|about|on|for|me|please|\d+)\b",
            "",
            request,
            flags=re.IGNORECASE
        ).strip()

        if not topic:
            topic = "General Computer Science"

        return generate_quiz(topic, number)

    # 2. Identify study plan requests
    elif any(word in request_lower for word in [
        "study plan", "schedule", "timetable"
    ]):

        number_match = re.search(
    r"\b(\d+)\s*[-]?\s*(days?|weeks?)\b",
    request_lower
)

        days = 5

        if number_match:
            days = int(number_match.group(1))

            if number_match.group(2).startswith("week"):
                days *= 7

        topic = re.sub(
            r"\b(create|make|prepare|a|an|study|plan|schedule|timetable|for|in|within|me|please|\d+|days?|weeks?)\b",
            "",
            request,
            flags=re.IGNORECASE
        ).strip()

        if not topic:
            topic = "Computer Science"

        return create_study_plan(topic, days)

    # 3. Identify explanation requests
    elif any(word in request_lower for word in [
        "explain", "what is", "describe", "define"
    ]):

        topic = re.sub(
            r"\b(explain|what is|describe|define|please|me|about)\b",
            "",
            request,
            flags=re.IGNORECASE
        ).strip()

        if not topic:
            topic = request

        return explain_concept(topic)

    # 4. Unknown request
    else:
        return (
            "I can help you with:\n"
            "1. Generate quizzes\n"
            "2. Create study plans\n"
            "3. Explain academic concepts\n\n"
            "Please try one of these requests."
        )
