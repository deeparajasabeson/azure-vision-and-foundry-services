from dotenv import load_dotenv
import os
from azure.ai.vision.face import FaceClient
from azure.ai.vision.face.models import FaceAttributeType, FaceDetectionModel,FaceRecognitionModel
from azure.core.credentials import AzureKeyCredential       
from PIL import Image, ImageDraw
from matplotlib import pyplot as plt
from azure.core.exceptions import HttpResponseError 

def main():     
    load_dotenv()  # Load environment variables from .env file
    endpoint = os.getenv("AI-SERVICE_ENDPOINT")
    key = os.getenv("AI-SERVICE_KEY")

    try:
        if not endpoint or not key:
            raise ValueError("Please set the AI-SERVICE_ENDPOINT and AI-SERVICE_KEY environment variables in the .env file.")   
        
        face_client = FaceClient(endpoint=endpoint, credential=AzureKeyCredential(key))
        image_path = "./images/MyAachi.jpg"  # Replace with the path to your image file
        with open(image_path, "rb") as image_file:
            image_data = image_file.read()      
            detected_faces = face_client.detect(
                image_content=image_data,
                return_face_attributes=[FaceAttributeType.AGE, 
                                        FaceAttributeType.HEAD_POSE,
                                        FaceAttributeType.OCCLUSION,
                                        FaceAttributeType.GLASSES,
                                        FaceAttributeType.MASK
                                        ],
                detection_model=FaceDetectionModel.DETECTION03,
                recognition_model=FaceRecognitionModel.RECOGNITION04,
                return_face_id=False
            )

        if not detected_faces:      
            print("No faces detected in the image.")
            return      
        else:
            face_count = len(detected_faces)
            print(f"Detected {face_count} face(s) in the image.\n")

            color = 'red'  # Color for the rectangle

            image = Image.open(image_path)
            draw = ImageDraw.Draw(image)
            face_count = 0
            fig = plt.figure(figsize=(10, 10))

            for face in detected_faces:
                face_count += 1
                rect = face.face_rectangle
                draw.rectangle([(rect.left, rect.top), (rect.left + rect.width, rect.top + rect.height)], outline='red', width=2)
                plt.text(rect.left, rect.top - 10, f"Face {face_count}", color='red', fontsize=12, weight='bold')
                
                print(f"Face number {face_count}:")
                print(f"Face ID: {face.face_id}")
                print(f" - Age: {face.face_attributes.age}")
                print(f" - Gender: {face.face_attributes.gender}")
                print(f" - Head Pose: {face.face_attributes.head}")
                print(f" - Occupation: {face.face_attributes.occupation}")
                print(f" - Glasses: {face.face_attributes.glasses}")
                print(f" - Mask: {face.face_attributes.mask}")

            plt.imshow(image)
            plt.axis('off')
            plt.show()
                    
    except HttpResponseError as ex:
        print(f"HTTP Response Error: {ex.message}")  

if __name__ == "__main__":
    main()