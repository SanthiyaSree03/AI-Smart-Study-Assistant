import ollama
from difflib import SequenceMatcher

MODEL = "qwen2.5:1.5b"   # try "qwen2.5:3b" if your PC can handle it

# ---------------------------------------------------------------
# Curriculum: Python controls the order, the model only teaches
# ---------------------------------------------------------------
CURRICULUM = [
    {"title": "Hello World and print()",
     "points": "what a program is, how print() works, running a .py file, comments with #"},
    {"title": "Variables and data types",
     "points": "variables as named boxes, int, float, str, bool, type()"},
    {"title": "Input and output",
     "points": "input() always returns a string, converting with int(), f-strings"},
    {"title": "Operators",
     "points": "arithmetic (+ - * / // % **), comparison (== != < >), logical (and, or, not)"},
    {"title": "Conditions (if / elif / else)",
     "points": "making decisions, indentation, comparison operators in conditions"},
    {"title": "Loops (for and while)",
     "points": "repeating work, range(), while with a stop condition, break"},
    {"title": "Lists",
     "points": "creating, indexing, append(), looping over a list, len()"},
    {"title": "Dictionaries and tuples",
     "points": "key-value pairs, accessing and adding items, tuples are immutable"},
    {"title": "Functions",
     "points": "def, parameters, return, why functions avoid repeated code"},
    {"title": "Error handling",
     "points": "try / except, common errors like ValueError and ZeroDivisionError"},
    {"title": "Files",
     "points": "open(), reading, writing, the with statement"},
    {"title": "Classes and objects (OOP)",
     "points": "class, __init__, attributes, methods, creating objects"},
]

NEXT_WORDS = ["next", "continue", "move on", "go ahead", "teach me", "you teach",
              "don't know", "dont know", "what's next", "whats next", "proceed"]

# ---------------------------------------------------------------
# Session state (one student per running program)
# ---------------------------------------------------------------
state = {"lesson": 0, "started": False}


def reset_tutor():
    state["lesson"] = 0
    state["started"] = False


# ---------------------------------------------------------------
# Prompt building: short, specific, changes every turn
# ---------------------------------------------------------------
BASE_PROMPT = """You are a friendly Python teacher for absolute beginners.
Use simple English. Never invent syntax. If unsure, say so.
Never repeat an explanation you already gave earlier in the chat.
Keep answers under 250 words. Use at most one short code example."""


def build_system_prompt(mode, lesson_index):
    lesson = CURRICULUM[lesson_index]
    covered = [c["title"] for c in CURRICULUM[:lesson_index]]
    covered_text = ", ".join(covered) if covered else "nothing yet"

    if mode == "teach":
        task = f"""CURRENT TASK: Teach the lesson "{lesson['title']}".
Cover only: {lesson['points']}.
Structure your answer exactly like this:
1. One-sentence definition.
2. A real-life analogy.
3. A small Python example (valid code).
4. What the example prints.
5. A practice task (do NOT give the answer).
End by asking the student to try the task and reply."""
    else:
        task = f"""CURRENT TASK: The student is on the lesson "{lesson['title']}".
Answer their message about this lesson only.
If they attempted the practice task, check it, praise what is right, and politely correct mistakes.
Do not re-teach the whole lesson. End by saying they can type 'next' to continue."""

    return f"""{BASE_PROMPT}

Topics already covered: {covered_text}. Do not re-teach them.

{task}"""


def wants_next(question):
    q = question.lower()
    return any(word in q for word in NEXT_WORDS)


def is_too_similar(new_text, history):
    """True if the new reply is almost identical to the last tutor reply."""
    for msg in reversed(history):
        if msg["role"] == "assistant":
            return SequenceMatcher(None, new_text, msg["content"]).ratio() > 0.75
    return False


# ---------------------------------------------------------------
# Main function (same signature as before)
# ---------------------------------------------------------------
def get_tutor_response(question, conversation_history):

    # Decide the mode: teach a new lesson, or answer a follow-up
    if not state["started"]:
        mode = "teach"
        state["started"] = True
    elif wants_next(question):
        if state["lesson"] < len(CURRICULUM) - 1:
            state["lesson"] += 1
            mode = "teach"
        else:
            return "You have finished the whole Python path! Ask me anything to revise."
    else:
        mode = "followup"

    lesson_index = state["lesson"]

    # Keep only the last 6 messages so the small model doesn't get confused
    recent_history = conversation_history[-6:]

    def ask(extra_instruction="", temperature=0.4):
        system = build_system_prompt(mode, lesson_index) + extra_instruction
        messages = [{"role": "system", "content": system}]
        messages.extend(recent_history)
        messages.append({"role": "user", "content": question})

        response = ollama.chat(
            model=MODEL,
            messages=messages,
            options={
                "temperature": temperature,
                "repeat_penalty": 1.15,
                "num_ctx": 4096,
                "num_predict": 600,
            },
        )
        return response.message.content

    answer = ask()

    # If the reply is a near-copy of the previous one, retry once
    if is_too_similar(answer, conversation_history):
        answer = ask(
            extra_instruction="\n\nYour last reply was repeated. "
                              "Say something NEW and do not reuse earlier examples.",
            temperature=0.7,
        )

    return answer