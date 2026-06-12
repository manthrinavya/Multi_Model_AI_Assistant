from dotenv import load_dotenv
import os
import google.generativeai as genai
from PIL import Image

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def get_gemini_response(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return str(e)

def get_image_response(prompt, image):
    try:

        # Ensure PIL image
        if not isinstance(image, Image.Image):
            image = Image.open(image)

        response = model.generate_content(
            [
                image,
                prompt
            ]
        )

        return response.text

    except Exception as e:
        return f"Image Error: {str(e)}"