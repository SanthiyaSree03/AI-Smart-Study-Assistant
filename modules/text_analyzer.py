
import ollama


# 1. Text Summarization
def summarize_text(text):

    prompt = f"""
    You are an expert text summarization assistant.

    Read the following study material carefully.

    Create a concise summary that:
    1. Includes all important concepts.
    2. Uses simple and clear English.
    3. Removes unnecessary repetition.
    4. Preserves the original meaning.
    5. Uses bullet points where appropriate.

    Do not add information that is not present
    in the original text.

    Study Material:
    {text}

    Provide only the summary.
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={"temperature": 0.3}
    )

    return response.message.content


# 2. Keyword Extraction
def extract_keywords(text):

    prompt = f"""
    You are an expert keyword extraction assistant.

    Read the following study material carefully.

    Extract the 8 most important keywords or phrases.

    Follow these rules:
    1. Select only meaningful words or phrases.
    2. Focus on important academic concepts.
    3. Avoid common words such as is, the, and, are.
    4. Do not repeat keywords.
    5. Return the keywords as a numbered list.
    6. Use simple English only.

    Study Material:
    {text}

    Extracted Keywords:
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={"temperature": 0.3}
    )

    return response.message.content


# 3. Sentiment Analysis
def analyze_sentiment(text):

    import re

    neutral_patterns = [
        r"\bis a\b",
        r"\bare\b",
        r"\bwas\b",
        r"\bwere\b",
        r"\bconsists of\b",
        r"\bdefined as\b"
    ]

    positive_words = [
        "love", "enjoy", "excellent", "amazing",
        "happy", "wonderful", "good", "great",
        "satisfied", "interesting"
    ]

    negative_words = [
        "hate", "difficult", "bad", "terrible",
        "poor", "angry", "sad", "dislike",
        "frustrated", "disappointed"
    ]

    text_lower = text.lower()

    # Check for clear positive or negative emotions
    has_positive = any(
        re.search(r"\b" + re.escape(word) + r"\b", text_lower)
        for word in positive_words
    )

    has_negative = any(
        re.search(r"\b" + re.escape(word) + r"\b", text_lower)
        for word in negative_words
    )

    if has_positive and not has_negative:
        return (
            "Sentiment: Positive\n"
            "Reason: The text contains positive emotional words."
        )

    if has_negative and not has_positive:
        return (
            "Sentiment: Negative\n"
            "Reason: The text contains negative emotional words."
        )

    # Ask AI to classify unclear or factual text
    prompt = f"""
    Classify the sentiment of this text as Positive,
    Negative, or Neutral.

    Neutral means the text provides factual information
    without expressing feelings or opinions.

    Do not classify a sentence as positive just because
    it contains words such as popular, famous, or common.

    Text: {text}

    Return:
    Sentiment: [Positive/Negative/Neutral]
    Reason: [Short explanation]
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={"temperature": 0}
    )

    return response.message.content


# 4. Important Points Extraction
def extract_important_points(text):

    prompt = f"""
    Read the following study material.

    Identify the five most important and distinct facts.

    Return a numbered list containing exactly 5 points.
    Keep each point short and use simple English.
    Combine related concepts into one point.
    Do not include introductions or conclusions.

    Study Material:
    {text}
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.1
        }
    )

    # Keep only the first five numbered points
    import re

    lines = response.message.content.splitlines()

    points = []

    for line in lines:

        match = re.match(r"^\s*(\d+)[.)]\s+(.+)", line)

        if match:
            points.append(match.group(2).strip())

        if len(points) == 5:
            break

    # Return exactly five points
    return "\n".join(
        f"{i}. {point}"
        for i, point in enumerate(points, start=1)
    )
