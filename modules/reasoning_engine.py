from modules.gemini_repo import (
    get_gemini_response,
    get_image_response
)

def analyze_user_intent(prompt):
    return "general_query"


def handle_ambiguity(prompt):
    return prompt


def process_request(prompt, image=None):

    print("IMAGE RECEIVED =", image)

    if image is not None:
        return get_image_response(
            prompt,
            image
        )

    return get_gemini_response(prompt)