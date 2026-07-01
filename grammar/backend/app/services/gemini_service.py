import google.generativeai as genai

from app.config import GEMINI_API_KEY
from app.utils.prompts import GRAMMAR_CHECK_PROMPT


# Configure Gemini using the API key
genai.configure(api_key=GEMINI_API_KEY)

# Load the Gemini model once when the application starts
model = genai.GenerativeModel("gemini-2.5-flash")


def check_grammar(text: str) -> dict:
    """
    Sends the user's text to Gemini and returns the grammar analysis.
    """

    try:
        # Create the final prompt
        prompt = GRAMMAR_CHECK_PROMPT.format(text=text)

        # Generate content
        response = model.generate_content(prompt)

        result = response.text.strip()

        return {
            "corrected_text": result,
            "grammar_explanation": "See Gemini response.",
            "vocabulary_suggestions": "Included in Gemini response."
        }

    except Exception as e:
        raise Exception(f"Gemini API Error: {str(e)}")