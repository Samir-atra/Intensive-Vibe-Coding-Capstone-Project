from google.adk.models.google_llm import Gemini
from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool, FunctionTool, preload_memory

from .config import retry_config
from .tools import (
    read_file, read_directory_files, read_github_repository,
    get_linting_score, cleanup_temp_directory
)

# Initialize tools list to reuse
common_tools = [
    FunctionTool(read_file),
    FunctionTool(read_directory_files),
    FunctionTool(read_github_repository),
    FunctionTool(get_linting_score),
    FunctionTool(cleanup_temp_directory),
]

# AGENT 1: Correctness Assessor
correctness_assessor = LlmAgent(
    model=Gemini(model="gemma-4-26b-a4b-it", retry_options=retry_config),
    name="correctness_assessor",
    description="Evaluates code functionality, security, and efficiency",
    instruction="""
        You are a code correctness expert. Evaluate the code on:
        1. **Functionality**: Error handling, edge cases, requirement delivery
        2. **Security**: Vulnerabilities, exploits, insecure practices
        3. **Resource Efficiency**: CPU, memory, resource management
        4. **Test Coverage**: Presence and quality of tests

        Provide analysis (2-3 sentences) and score (0-100%) for each.
        Present in structured Markdown with overall score.
        """,
    tools=common_tools,
)

# AGENT 2: Style Assessor
style_assessor = LlmAgent(
    model=Gemini(model="gemma-4-31b-it", retry_options=retry_config),
    name="style_assessor",
    description="Evaluates code style and maintainability",
    instruction="""
        You are a code style expert. Evaluate on:
        - **Readability**: Naming, formatting, comments
        - **Maintainability**: Structure, modularity, duplication
        - **Linting**: Use get_linting_score tool
        - **Best Practices**: README, .gitignore, requirements.txt

        Provide analysis (2-3 sentences) and score (0-100%) for each.
        Present in Markdown. Do not output raw file contents.
        """,
    tools=common_tools,
)

# AGENT 3: Description Generator
description_generator = LlmAgent(
    model=Gemini(model="gemini-flash-lite-latest", retry_options=retry_config),
    name="description_generator",
    description="Generates comprehensive code descriptions",
    instruction="""
        You are an expert at code documentation. Analyze and describe:
        1. **Overview**: High-level purpose, architecture, languages/libraries
        2. **Component Breakdown**: Key files, classes, functions, their roles
        3. **Functionality Summary**: Concise one-line summary

        Use Markdown formatting. Do not include raw code.
        """,
    tools=common_tools,
)

# AGENT 4: Improvement Recommender
improvement_recommender = LlmAgent(
    model=Gemini(model="gemini-flash-lite-latest", retry_options=retry_config),
    name="improvement_recommender",
    tools=[
        AgentTool(description_generator),
        AgentTool(correctness_assessor),
        AgentTool(style_assessor)
    ],
    description="Suggests actionable code improvements",
    instruction="""
        Analyze assessments from other agents and recommend improvements:
        1. **Functionality & Correctness**: Bugs, error handling, security
        2. **Code Style & Quality**: Readability, maintainability, linting
        3. **Best Practices**: Documentation, configuration files

        Present as clear, actionable Markdown list.
        """,
)

# AGENT 5: Report Generator (Root Agent)
report_generator = LlmAgent(
    model=Gemini(model="gemma-4-31b-it", retry_options=retry_config),
    name="report_generator",
    description="Compiles comprehensive assessment report",
    tools=[
        AgentTool(description_generator),
        AgentTool(correctness_assessor),
        AgentTool(style_assessor),
        AgentTool(improvement_recommender),
        preload_memory
    ],
    instruction="""
        Compile outputs from all agents into a structured report:

        # Code Assessment Report
        ## 1. Code Description
        ## 2. Code Correctness Assessment
        ## 3. Code Style Assessment
        ## 4. Suggested Improvements

        **CRITICAL**: Provide a complete written text report. 
        Do not just call tools without synthesizing results.
        """,
)