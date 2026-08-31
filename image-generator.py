from azure.identity import DefaultAzureCredential
import os
from pathlib import Path
import base64
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from openai import OpenAI    

def main():     
    # Load environment variables from .env file
    load_dotenv()

    # Get the project endpoint and model name from environment variables
    project_endpoint = os.getenv("PROJECT_OPENAI_ENDPOINT")
    image_model_name = os.getenv("IMAGE_MODEL_NAME")  
    api_key = os.getenv("PROJECT_KEY")

    if not project_endpoint or not image_model_name or not api_key:
        raise ValueError("PROJECT_OPENAI_ENDPOINT and IMAGE_MODEL_NAME and PROJECT_KEY must be set in the environment or .env file.")
        
    # Create an AIProjectClient using DefaultAzureCredential
    credential = DefaultAzureCredential()

    # Create an AIProjectClient instance and connect to OpenAI models
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    client = OpenAI(
        api_key=api_key, 
        base_url=project_endpoint
    )
    
    while True: 
        # Get user input for the image analysis prompt
        user_prompt = input("Enter your prompt for image generation (or type 'exit' to quit): ")
        if user_prompt.lower() == 'exit':
            break   

        # send the request to the OpenAI API
        response = client.images.generate(
            model=image_model_name,
            prompt=user_prompt,
            size="1024x1024",
            n=2,
            quality="high",
            output_format="jpeg"
        )

        # get the generated image data (base64 encoded)
        generated_image_data_base64 = response.data[0].b64_json
        image_data = base64.b64decode(generated_image_data_base64)

        # save the generated image to a file
        output_image_path = Path(f"output/generated_image_{user_prompt.replace(' ', '_')}.jpeg")
        
        Path("output").mkdir(parents=True, exist_ok=True)
        output_image_path.write_bytes(image_data)

        print(f"\n Generated image saved to: {output_image_path}\n")
        print("-" * 60)

if __name__ == "__main__":
    main()  