
import os

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Read Foundry configuration
endpoint = os.getenv("FOUNDRY_ENDPOINT")
deployment_name = os.getenv("FOUNDRY_DEPLOYMENT")
api_key = os.getenv("FOUNDRY_API_KEY")

# Validate configuration
if not all([endpoint, deployment_name, api_key]):
    raise ValueError("Missing Foundry configuration in .env")

# Initialize Foundry client
client = OpenAI(
    base_url=endpoint,
    api_key=api_key,
)

# Send a request to the deployed model
completion = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {
            "role": "user",
            "content": "What is the capital of France?",
        }
    ],
)

# Display response
print("\nModel:", deployment_name)
print("Response:", completion.choices[0].message.content)
