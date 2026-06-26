from google.genai import Client

# Initialize the client
client = Client()

# The model requires the Interactions API, which is typically handled via chat sessions.
# Creating a chat session often maps to the required interactions flow.
try:
    print("Creating chat session for deep research model...")
    chat = client.chats.create(model='models/deep-research-preview-04-2026')
    
    print("Sending message...")
    response = chat.send_message("What is the current state of deep reasoning models in software engineering?")
    
    print("Response:")
    print(response.text)
except Exception as e:
    print(f"Error interacting with model: {e}")
