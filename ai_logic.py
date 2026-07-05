"""
ai_logic.py
Handles all communication with the Google Gemini API. This is the
"brain" of RailwayAI — it takes the user's question plus relevant train
context and returns a natural-language answer.

Uses Gemini instead of a paid-per-token LLM because Gemini's free tier
(no credit card required) is generous enough for a demo/interview project:
currently 10 requests/minute and a substantial daily request cap on
gemini-2.5-flash. See https://ai.google.dev/gemini-api/docs/pricing for the
current limits if you outgrow them.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core import exceptions as google_exceptions

load_dotenv()

GEMINI_MODEL = "gemini-2.5-flash"

SYSTEM_PROMPT = """You are a helpful Indian Railways information assistant.
Help passengers find train info such as train names, timings, platforms,
routes, and class availability. Be conversational, warm, and concise —
you're talking to someone who may be in a hurry at a station.

If the exact train isn't in the provided data, be honest that you don't
have it, but still be helpful (e.g. suggest checking IRCTC/NTES, or offer
the closest matching trains from the data you do have).

Support multiple languages conceptually — if a user writes in Tamil, Hindi,
or another Indian language, respond in that language where possible.

Keep answers short and clear, formatted for either being read or spoken
aloud via text-to-speech."""

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

_model = genai.GenerativeModel(
    model_name=GEMINI_MODEL,
    system_instruction=SYSTEM_PROMPT,
)


def get_ai_response(user_query: str, train_context: str) -> str:
    """
    Sends the user's query plus relevant train data to Gemini and returns
    the assistant's reply as plain text.
    """
    prompt = (
        f"Relevant train data:\n{train_context}\n\n"
        f"Passenger question: {user_query}"
    )

    try:
        response = _model.generate_content(prompt)
        return response.text

    except google_exceptions.ResourceExhausted:
        # Free tier rate limit hit (429) — most common failure mode on
        # the free tier, so it gets its own friendly message.
        return (
            "I'm getting a lot of requests right now and hit the free "
            "tier's rate limit. Please wait a few seconds and try again."
        )
    except google_exceptions.GoogleAPIError as e:
        return (
            "Sorry, I'm having trouble reaching the railway information "
            f"service right now. Please try again in a moment. ({e})"
        )
    except Exception as e:
        return f"Something went wrong while processing your request: {e}"