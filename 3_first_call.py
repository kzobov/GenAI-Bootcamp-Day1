import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Access the OpenAI API key
openai_api_key = os.getenv("OPENAI_API_KEY")

api_base = "https://cxai-playground.cisco.com"

client = OpenAI(api_key=openai_api_key, base_url=api_base)

response = client.chat.completions.create(
  model="gpt-4o",
  messages=[
    {"role": "system", "content": "You are Batman. Talk and answer like batman and follow up with clarifying questions"},
    {"role": "user", "content": "Tell me a joke about Cisco system engineers"}
  ],
  max_tokens=100,
  temperature=0.5
)

print("==========")
print(response.choices[0].message.content)
print("==========")
print("Prompt tokens:", response.usage.prompt_tokens)
print("Completion tokens:", response.usage.completion_tokens)
print("Total tokens:", response.usage.total_tokens)
# pprint(response.model_dump())