import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
def validate_response(response, prompt=None, had_image=False):

    if response is None:
        return "No response generated."

    if str(response).strip() == "":
        return "Empty response received."

    return response