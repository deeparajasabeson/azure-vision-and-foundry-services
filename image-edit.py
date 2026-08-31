import os
import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI 
from datetime import datetime   

def main():     
    # Load environment variables from .env file
    load_dotenv()

    # Get the project endpoint and model name from environment variables
    project_endpoint = os.getenv("PROJECT_OPENAI_ENDPOINT")
    image_model_name = os.getenv("IMAGE_MODEL_NAME")  
    api_key = os.getenv("PROJECT_KEY")

    if not project_endpoint or not image_model_name or not api_key:
        raise ValueError("PROJECT_OPENAI_ENDPOINT and IMAGE_MODEL_NAME and PROJECT_KEY must be set in the environment or .env file.")
        
    # Create an AIProjectClient instance and connect to OpenAI models
    client = OpenAI(
        api_key=api_key, 
        base_url=project_endpoint
    )
    image_path = Path("./images/iyyamma-iyyappa.png")
    if not image_path.exists(): 
        raise FileNotFoundError( 
            f"Image not found: {image_path}" 
        )

    print("Azure AI Foundry - Image Editor")
    print("Type 'exit' or 'quit' to stop.")

    while True:
        # Get user input for the image editing prompt
        user_prompt = input("Enter your prompt for image editing: ").strip()
        if user_prompt.lower() in ['exit', 'quit']:
            break

        # Prevent empty prompts 
        if not user_prompt: 
            print("Prompt cannot be empty.")
            continue

        # Read the image file and encode it to base64
        with open(image_path, "rb") as image_file:

            # Send the request to the OpenAI API for image editing
            response = client.images.edit(
                model=image_model_name,
                prompt=user_prompt,
                image=image_file,
                size="1024x1024",
                n=1,
                quality="medium",
                output_format="jpeg"
            )

            # Get the edited image data (base64 encoded)
            edited_image_data_base64 = response.data[0].b64_json

            # Decode Base64 into binary image data
            edited_image_data = base64.b64decode(
                edited_image_data_base64
            )

            # Create a safe filename with timesstamp for the edited image        
            timestamp = datetime.now().strftime("%Y%m%d_%H%M")
            output_dir = Path("./images/edited")
            output_dir.mkdir(parents=True, exist_ok=True)

            output_image_path = (
                output_dir / f"edited_image_{timestamp}.jpeg"
            )

            # Save edited image 
            output_image_path.write_bytes( 
                edited_image_data 
            )

            print(
                f"\n Edited image saved to: {output_image_path}\n"
                )
            print("-" * 60)

if __name__ == "__main__":
    main()  
