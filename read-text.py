from dotenv import load_dotenv
import os
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.exceptions import HttpResponseError

def main():
    load_dotenv()  # Load environment variables from .env file
    aiservice_endpoint = os.getenv("AI-SERVICE_ENDPOINT")
    aiservice_key = os.getenv("AI-SERVICE_KEY")

    try:
        if aiservice_endpoint and aiservice_key:
            print(f"AI Service Endpoint: {aiservice_endpoint}")
            print(f"AI Service Key: {aiservice_key}\n\n")
        else:
            print("Error: AI Foundry project endpoint or key is not set in the environment variables.")
            print("Environment variables not set properly.")
            return

        client = ImageAnalysisClient(endpoint=aiservice_endpoint, credential=AzureKeyCredential(aiservice_key)) 
        image_path = "./images/ShoppingList.jpg"  # Replace with the path to your image file
        features = [VisualFeatures.READ]

        with open(image_path, "rb") as image_file:
            image_data = image_file.read()      
            analysis_result = client.analyze(image_data=image_data, 
                                             visual_features=features)

        if(analysis_result.caption):
            print("Caption detected in the image:")
            print(f"Caption: {analysis_result.caption.text} (Confidence: {analysis_result.caption.confidence})\n")
        else:
            print("No caption generated for the image.")    

        if analysis_result.read is not None:
            print("\nText read from the image:")
            for line in analysis_result.read.blocks[0].lines:
                print(f" - {line.text}")    
        else:
            print("No text found in the image.") 

    except HttpResponseError as ex:
        print(f"HTTP Response Error: {ex.message}")  

if __name__ == "__main__":
    main()  