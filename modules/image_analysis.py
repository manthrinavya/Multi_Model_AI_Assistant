from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def get_image_response(prompt, image):

    try:
        model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

        if not prompt:
            prompt = "Describe this image in detail."

        response = model.generate_content(
            [prompt, image]
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"