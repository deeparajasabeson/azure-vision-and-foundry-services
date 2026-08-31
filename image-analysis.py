from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
import os
import base64

def main():
    # Load environment variables from .env file
    load_dotenv()

    # Get the project endpoint and model name from environment variables
    project_endpoint = os.getenv("PROJECT_ENDPOINT")
    model_name = os.getenv("IMAGE_MODEL_NAME")  

    if not project_endpoint or not model_name:
        raise ValueError("PROJECT_ENDPOINT and Model Name  must be set in the environment or .env file.")
    
    # Create an AIProjectClient using DefaultAzureCredential
    credential = DefaultAzureCredential()

    # Create an AIProjectClient instance and connect to OpenAI models
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    client = project.get_openai_client()

    # Example: Analyze an image using the image model
    image_path = "./images/MyAachi.jpg"

    with open(image_path, "rb") as image_file:
        image_data = image_file.read()
        encoded_image = base64.b64encode(image_data).decode("utf-8")

    while True: 
        # Get user input for the image analysis prompt
        user_prompt = input("Enter your prompt for image analysis (or type 'exit' to quit): ")
        if user_prompt.lower() == 'exit':
            break   

        # send the request to the OpenAI API
        response = client.responses.create(
            model=model_name,
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": user_prompt 
                        },
                        {
                            "type": "input_image",
                            "image_url": f"data:image/jpeg;base64,{encoded_image}"
                        }
                    ]
                }
            ],
        )

        # Print the responses from the model
        print("Model Response:")
        print("-" * 60)  # Print a separator line for clarity
        print(response.output_text)
        print("-" * 60)  # Print a separator line for clarity
 
if __name__ == "__main__":
    main()