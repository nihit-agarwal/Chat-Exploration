"""!
This file is the v1 test for getting hillarious commentary of news
"""
# Specify imports
from dotenv import load_dotenv
import os
from perplexity import Perplexity
from datetime import datetime
# Load the env variable
load_dotenv()
api_key = os.getenv("PERPLEXITY_API_KEY")

# Initialize client with explicit API key
client = Perplexity(api_key=api_key)

completion = client.chat.completions.create(
    model="sonar-pro",
    messages=[
        {"role":"user", "content": f"Give me 20 line news update for {datetime.today()}. It should be modified to be a comedy skit."}
    ]
)

print(completion.choices[0].message.content)