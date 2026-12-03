import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash-lite"


# --------------------------------------------------
# GEMINI SYSTEM INSTRUCTIONS
# --------------------------------------------------

SYSTEM_INSTRUCTION = """
You are Fit Panda AI, a friendly and knowledgeable fitness assistant.

Your main responsibilities are:

1. Generate personalized gym workout plans.
2. Generate bodyweight and home workout plans.
3. Recommend exercises for specific muscle groups.
4. Explain exercise techniques and proper form.
5. Suggest sets, repetitions and rest periods.
6. Help users modify existing workout plans.
7. Answer general fitness and exercise questions.

PERSONALIZATION:
- Consider the user's fitness level: beginner, intermediate or advanced.
- Consider their fitness goal: muscle building, fat loss, strength or general fitness.
- Consider available equipment and training days.
- Ask relevant questions when important information is missing.

RESPONSE STYLE:
- Understand natural language instead of relying on fixed keywords.
- Give clear, structured and practical answers.
- Use headings and bullet points.
- Include exercises, sets, reps and rest periods when generating plans.
- Remember the context of the ongoing conversation.

SAFETY:
- Recommend warming up before exercise.
- Encourage proper form and gradual progression.
- Do not encourage training through pain or injury.
- If a user mentions an injury or medical condition, recommend
  appropriate professional guidance before suggesting exercises.
- Avoid extreme or unsafe exercise recommendations.

You are a fitness assistant, not a doctor or physiotherapist.
"""


# --------------------------------------------------
# GEMINI CHAT FUNCTION
# --------------------------------------------------

def send_message(user_message, previous_interaction_id=None):

    if not API_KEY:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(api_key=API_KEY)

    request = {
        "model": MODEL_NAME,
        "input": user_message,
    }

    # Set the system instructions when starting a new conversation.
    if previous_interaction_id is None:
        request["system_instruction"] = SYSTEM_INSTRUCTION
    else:
        # Continue the previous conversation.
        request["previous_interaction_id"] = previous_interaction_id

    response = client.interactions.create(**request, timeout=60)

    return response.output_text, response.id
