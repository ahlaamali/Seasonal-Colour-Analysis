import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

class ColorRecommendation(BaseModel):
    name: str
    hex: str
    reason: str


class RecommendationResponse(BaseModel):
    recommendations: list[ColorRecommendation]



def recommend_colors(season, dominant_hex):

    prompt = f"""
    You are a seasonal colour recommendation assistant.

    The user's seasonal palette is: {season}

    The garment's dominant HEX colours are:
    {dominant_hex}

    Recommend 3 complementary clothing colours to the user's uploaded photo.

    For each recommendation, provide:
    - Colour name
    - Valid HEX code
    - One sentence explanation of why it pairs well with the inputted photo and aligns with the chosen palette.

    Do not change the user's seasonal classification.
    """

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RecommendationResponse
        )
    )

    result = RecommendationResponse.model_validate_json(
        response.text
    )
    print(result)

    return result.model_dump()
