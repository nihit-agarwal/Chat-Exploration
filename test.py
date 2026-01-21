from dotenv import load_dotenv
import os
from perplexity import Perplexity

# Load the env variable
load_dotenv()
api_key = os.getenv("PERPLEXITY_API_KEY")

# Initialize client with explicit API key
client = Perplexity(api_key=api_key)

completion = client.chat.completions.create(
    model="sonar-pro",
    messages=[
        {"role":"user", "content": "What was the word of the year 2025 ?"}
    ]
)

print(completion.choices[0].message.content)