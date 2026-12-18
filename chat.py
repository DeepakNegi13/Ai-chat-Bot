from google import genai
import config


# Only run this block for Gemini Developer API
client = genai.Client(api_key=config.GEMINI_API_KEY)


def response(input:str,prev_data:list[dict[str,str]]) -> str:
  instruction = f"""
  this is our  previous coversation: {prev_data},
  and this time i ask you :
  {input}
  """
  response_1 = client.models.generate_content(
    model=config.GEMINI_MODEL,
    contents=instruction,
  )
  return response_1.text

