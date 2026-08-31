from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
import os

def main():
    # Load environment variables from .env file
    load_dotenv()

    # Get the project endpoint from environment variables
    project_endpoint = os.getenv("PROJECT_ENDPOINT")
    model_name = os.getenv("MODEL_NAME")

    if not project_endpoint or not model_name:
        raise ValueError("PROJECT_ENDPOINT and MODEL_NAMEmust be set in the environment or .env file.")

    # Create an AIProjectsClient instance and connect to Azure AI Projects
    credential = DefaultAzureCredential()
    project = AIProjectClient(
        endpoint=project_endpoint, 
        credential=credential
    )
    client = project.get_openai_client()
    print(f"Connected to Azure AI Projects at {project_endpoint}")

    ticket_text = """
    I received the wrong product in my order.
    I ordered a wireless keyboard but received a wired one.
    I would like to return the product and get a refund.
    Please advice on the return process.
    """
    system_prompt = """
    You are a sentiment and tone analysis agent.
    Identify each distinct concern or topic raised in the text.
    For each concern report :
    - Concern / Topic
    - Sentiment (Positive, Negative, Neutral, Mixed)
    - Tone (Formal, Informal, Friendly, Urgent)
    - Intensity Score (1-10)
    - Short rationale for the sentiment and tone classification.
    Finally, provide the overall tone of the message.
    """

    response = client.responses.create(
        model=model_name,   
        instructions=system_prompt,
        input=ticket_text
    )

    print("Sentiment and Tone Analysis:")
    print(f"Response: {response.output_text}")
    print("-" * 60)  # Print a separator line for clarity

if __name__ == "__main__":
    main()  