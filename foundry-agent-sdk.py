from typing import Type

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from dotenv import load_dotenv
import os

load_dotenv()
endpoint = os.getenv("PROJECT_ENDPOINT")
model_name = os.getenv("MODEL_NAME")

credential = DefaultAzureCredential()
client = AIProjectClient(
    endpoint=endpoint, 
    credential=credential
)

agent_name = os.getenv("AGENT_NAME")
agent_version = os.getenv("AGENT_VERSION")

openai_client = client.get_openai_client()
conversation = []
print("=== Azure AI Foundry Agent Chat ===")
print("Type 'exit' to quit.")

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    conversation.append({"role": "user", "content": user_input})

    # Send the user input to the Azure AI Foundry Agent
    response = openai_client.responses.create(
        input=conversation,
        extra_body={
            "agent_reference":{
                "name": agent_name,
                "version": agent_version,
                "type": "agent_reference"
            }
        }
    )

    assistant_message = response.output_text
    conversation.append({"role": "assistant", "content": assistant_message})
    print(f"Agent: {assistant_message}")


print("=== Conversation Ended ===")
