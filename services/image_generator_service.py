from google import genai
from google.genai import types
from models.image_manager import ImageManager
from models.prompt_manager import PromptManager

class ImageGeneratorService:
    def __init__(self):
        self.image_manager = ImageManager()
        api_key = "AIzaSyBym9-hhkd-dSSf-PJaofmUCqg5xJgCzXA"
        base_url = "https://generativelanguage.googleapis.com/"
        self.gemini_client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                base_url=base_url,
            ),
        )

    def generate_image(self, user_input: str) -> str:
        prompt = PromptManager.format_prompt(user_input)
        try:
            response = self.gemini_client.models.generate_images(
                model='imagen-3.0-generate-002',
                prompt=prompt,
                config=types.GenerateImagesConfig(number_of_images=1)
            )
            image = response.generated_images[0]
            return self.image_manager.add_image(prompt, image)
        except Exception as e:
            raise RuntimeError(f"Error generating image: {str(e)}")
    
    def get_all_images(self):
        return self.image_manager.get_images()
    