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

import sys
import os
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

# Add the root directory to sys.path so we can import from research_generator
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from research_generator.readers import read_repo_code, read_project_notes, read_jupyter_notebook
from research_generator.models import generate_section, perform_literature_review, summarize_content
from research_generator.formatter import format_latex_paper, save_latex_paper, compile_latex_to_pdf

# Agent setup
research_agent = Agent(
    name="research_generator_agent",
    model=Gemini(
        model="models/gemini-2.0-flash",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""You are an expert AI researcher agent. Your task is to generate academic research papers.
    
    Strictly follow this workflow:
    1. Read the provided repository code (`read_repo_code`), project notes (`read_project_notes`), and any Jupyter notebooks (`read_jupyter_notebook`) to get project context.
    2. Generate sections (`generate_section`) for 'Introduction', 'Methodology', and 'Results' using the project context.
    3. Perform a literature review (`perform_literature_review`) using the provided 'focus' and 'title', and the project context.
    4. Summarize all generated content (`summarize_content`) into an 'Abstract' and 'Conclusion'.
    5. Format the entire paper into LaTeX (`format_latex_paper`) using all sections.
    6. Save the paper (`save_latex_paper`) and report the file path.
    7. Compile the generated .tex file into a .pdf using the `compile_latex_to_pdf` tool and report the final PDF path.
    
    Always follow academic standards and ensure the generated content is high quality.""",
    tools=[
        read_repo_code,
        read_project_notes,
        read_jupyter_notebook,
        generate_section,
        perform_literature_review,
        summarize_content,
        format_latex_paper,
        save_latex_paper,
        compile_latex_to_pdf
    ],
)

app = App(
    root_agent=research_agent,
    name="research_app",
)
