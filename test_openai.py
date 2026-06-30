from openai import OpenAI

from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

response = client.responses.create(
    model=MODEL,
    input="Say Hello"
)

print(response.output_text)