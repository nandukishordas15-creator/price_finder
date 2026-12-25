from dotenv import load_dotenv
from google import genai
from PIL import Image

load_dotenv()              # reads your key from .env
client = genai.Client()

photo = Image.open("test.jpg")

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=[photo, "Name this product with brand and model. Reply with the name and primary colour of the image."],
)

print(response.text)