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

    text_to_translate = """
    Hello, how are you?
    Hi Team,
    Our internet keeps dropping every 10 minutes for the last 1 hour.  
    This is affecting our sales team and we need this fixed today.
    """

    for target in ["hi", "es", "fr", "de", "ja", "zh", 'ta', 'te', 'kn', 'ml', 'pa', 'gu', 'or', 'as']:
        prompt = f"""
        You are a helpful assistant that translates text into the target language.
        Translate the following text into {target}:
        {text_to_translate}
        """

        response = client.chat.completions.create(
            model = model_name, 
            messages=[
                {"role": "system", "content": "You are a helpful assistant"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.5,
        )

        translation = response.choices[0].message.content
        print(f"Translated text to {target}: {translation}")
        print("-" * 100)  # Print a separator line for clarity

if __name__ == "__main__":
    main()  