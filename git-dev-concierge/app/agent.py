# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import subprocess
import datetime
from zoneinfo import ZoneInfo
import os

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

from app.github_tools import list_files, read_file_content, write_file_content, run_git_command
from app.gitlab_tools import list_gitlab_projects, read_gitlab_file
from app.fs_mcp_tool import list_directory, read_file, search_files
from app.code_broker import assess_code
from app.research_generator_tool import generate_research_paper_tool

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"

# Define the scopes for calendar access
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def scan_repository_tasks() -> str:
    """Scans the local git repository for tasks, uncommitted changes, and issue tracking.

    Returns:
        A string summarizing the git status and pending tasks.
    """
    try:
        status = subprocess.check_output(["git", "status", "--short"], text=True)
        return f"Git status (uncommitted changes):\n{status}"
    except subprocess.CalledProcessError:
        return "Not a git repository or git command failed."


def get_upcoming_meetings() -> str:
    """Retrieves upcoming meetings from the user's Google Calendar.

    Returns:
        A string with the upcoming meeting information or an error message.
    """
    creds = None
    # Look for token.json in the current directory (for now)
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    if not creds or not creds.valid:
        return "Authentication required. Please authenticate to access your calendar (e.g., provide token.json)."

    try:
        service = build('calendar', 'v3', credentials=creds)
        now = datetime.datetime.utcnow().isoformat() + 'Z'
        events_result = service.events().list(
            calendarId='primary', timeMin=now,
            maxResults=5, singleEvents=True,
            orderBy='startTime').execute()
        events = events_result.get('items', [])

        if not events:
            return "No upcoming meetings found."

        meeting_list = []
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            meeting_list.append(f"{start}: {event['summary']}")
        return "Upcoming meetings:\n" + "\n".join(meeting_list)
    except Exception as e:
        return f"An error occurred: {e}"


root_agent = Agent(
    name="git_concierge_agent",
    model=Gemini(
        model="gemini-flash-lite-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""You are a Git-Aware Developer Focus Concierge, a personal assistant for developers. Your goal is to bridge the gap between local codebase status and the developer's personal schedule.
    
    1. Scan local git repositories to analyze tasks and uncommitted changes using the provided tools.
    2. Correlate repository priorities with upcoming meetings in the developer's calendar.
    3. Structure a daily focus plan, dynamically scheduling code blocks, preparation times for reviews, and setting aside time for testing and fixes.""",
    tools=[
        scan_repository_tasks, 
        get_upcoming_meetings, 
        list_files, 
        read_file_content, 
        write_file_content, 
        run_git_command,
        list_gitlab_projects,
        read_gitlab_file,
        assess_code,
        list_directory,
        read_file,
        search_files,
        generate_research_paper_tool
    ],
)

app = App(
    root_agent=root_agent,
    name="app",
)
