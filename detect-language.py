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

    documents = [
        "मेरा भुगतान सफल हो गया लेकिन ऑर्डर अभी तक कन्फर्म नहीं हुआ है। कृपया जांच करें।",
        "I received the wrong product in my order. I ordered a wireless keyboard but received a wired one.",
        "Bonjour, je ne peux plus accéder à mon compte bancaire depuis ce matin.",
        "昨日から社内システムにログインできません。業務に支障が出ていますので至急ご対応ください。"        
    ]

    print("\nDetecting languages for the provided documents:")
    for i, doc in enumerate(documents):
        response = client.responses.create(
            model=model_name,
            instructions="Detect the language of the following text.  Respond only with the Langulage name in English.",
            input=doc
        )
        print(f"Document {i+1}: {doc}")
        print(f"Detected Language: {response.output_text}\n")

if __name__ == "__main__":
    main()  