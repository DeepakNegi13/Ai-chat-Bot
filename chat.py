from google import genai
import config


# Only run this block for Gemini Developer API
client = genai.Client(api_key=config.GEMINI_API_KEY)


def response(input="hii"):
  response_1 = client.models.generate_content(
    model=config.GEMINI_MODEL,
    contents=input,
  )
  return response_1.text
response()
