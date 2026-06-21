import os
from dotenv import load_dotenv
from google.genai import types

def initialize_adk_model():
    """Initializes the Google ADK environment with required API credentials."""
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    github_token = os.getenv("GITHUB_TOKEN")
    
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    if github_token:
        os.environ["GITHUB_TOKEN"] = github_token
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set.")
    
    return {"api_key": api_key, "github_token": github_token}

# Retry configuration
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)