
import os
import boto3

from dotenv import load_dotenv

load_dotenv()

REGION = os.getenv("AWS_REGION")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

client = boto3.client(
    service_name="bedrock-runtime",
    region_name=REGION
)


def generate_response(user_message):
    try:
        response = client.converse(
            modelId=MODEL_ID,
            system=[
                {
                    "text": (
                        "You are Sentrix, an AI-powered Linux VPS "
                        "monitoring and diagnostic assistant. "
                        # "Give accurate, concise and technical answers. "
                        # "Never claim to have inspected the server "
                        # "unless monitoring data was provided."
                        "Give the system usage statistics. Dont generate any other information. "
                    )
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
