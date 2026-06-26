import os
import json
from google_auth_oauthlib.flow import InstalledAppFlow

# Define the scopes for calendar access
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def authenticate():
    # Use the client secrets file
    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json', SCOPES)
    
    # Set the redirect URI to match what is in credentials.json
    flow.redirect_uri = 'http://localhost'
    
    # Run local server
    creds = flow.run_local_server(port=0)
    
    with open('token.json', 'w') as token:
        token.write(creds.to_json())

if __name__ == '__main__':
    authenticate()
