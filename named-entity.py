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
    Subject: Critical API outage affecting production environment
    
    Hello Support,

    My name is David from Northwind Retail regarding ticket INC-78215.

    Since the deployment of API Gateway v5.4 on 15 August 2026, 
    our production APIs have been returning intermittent HTTP 502 error.
    Nearly 40% of customer requests are failing, which is affecting online
    orders and payment processing.

    Our Platinum SLA guarantees a one-hour response time, but it has already been
    over two hours without any meaningful update.  If this issue is not 
    resolved today, we will be requesting the Rs.75K  service credit as
    specified in our enterprise agreeement.

    I would also like to acknowledge Sophia from your support team.  She
    quickly gathered diagnostic logs and kept us informed during the initial
    investigation.  However, we need a resolution as soon as possible.
    Please escalate this issue to the engineering team and provide a detailed
    update on the root cause and expected resolution time.
    """
    system_prompt = """
        You are an AI information extraction assistant.
        Analyze the customer support ticket and identify structured information.
        Return only a valid JSON object with the following schema:
        {
            "entitities": [
                {
                    "text": "...",
                    "category": "person | organization | product | location | date | time | event | ticket_id | sla_tier | monetary_amount "
                }
            ], 
            "topics": [
                "short topic label", 
                "short topic label"
            ]
        }

        Extraction Rules:
        - Extract all relevant entitites without duplicates.
        - Use only the allowed categories for entities.
        - Topics should be concisse and relevant to the ticket content. (2-5 words each)
        - Do not infer information that is not explicitly mentioned in the ticket.
        - Do not include explanations, markdown, or additional text.
        - Return valid JSON only.
    """
    response = client.responses.create(
        model=model_name,   
        instructions=system_prompt,
        input=ticket_text
    )
    
    print("-" * 60)  # Print a separator line for clarity
    print(f"Response: {response.output_text}")
    print("-" * 60)  # Print a separator line for clarity

if __name__ == "__main__":
    main()  