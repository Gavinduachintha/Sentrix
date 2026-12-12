
import os
import boto3

from dotenv import load_dotenv
from agent.prompt_loader import load_system_prompt

load_dotenv()

REGION = os.getenv("AWS_REGION")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

client = boto3.client(
    service_name="bedrock-runtime",
    region_name=REGION
)

SYSTEM_PROMPT = load_system_prompt()

def generate_response(user_message):
    try:
        response = client.converse(
            modelId=MODEL_ID,
            system=[
                {
                   "text": SYSTEM_PROMPT
                }
            ],
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"text": user_message}
                    ]
                }
            ],
            inferenceConfig={
                "maxTokens": 512,
                "temperature": 0.3
            }
        )

        return response["output"]["message"]["content"][0]["text"]

    except Exception as e:
        print(f"Bedrock error: {e}")
        return "Sorry, I couldn't process your request."
