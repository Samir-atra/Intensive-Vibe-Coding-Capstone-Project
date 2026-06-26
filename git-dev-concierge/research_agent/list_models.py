import os
from google.genai import Client

# Ensure the API key is set
api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GOOGLE_API_KEY or GEMINI_API_KEY environment variable not set.")
    exit(1)

client = Client(api_key=api_key)

print("Fetching available models...")
try:
    # List models
    models = client.models.list()
    
    print(f"{'Model Name':<50} | {'Description'}")
    print("-" * 80)
    for model in models:
        # Some models might not have a description
        name = model.name
        description = getattr(model, 'description', 'No description available')
        print(f"{name:<50} | {description}")

except Exception as e:
    print(f"An error occurred while listing models: {e}")
