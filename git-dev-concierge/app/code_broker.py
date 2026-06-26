import asyncio
import sys
import os

# Add the code_broker directory to sys.path to ensure its modules can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from code_broker.main import assess_code as run_code_assessment

async def assess_code(target_path: str) -> str:
    """
    Assesses code style, functionality, and suggests improvements for a given file
    or repository using the new code_broker tool.

    Args:
        target_path: The path to the code file, directory, or repository URL.

    Returns:
        A status message indicating the assessment has started.
    """
    try:
        # Run the async assessment
        # The code_broker.main.assess_code prints the report and displays it in browser
        await run_code_assessment(target_path)
        return f"Assessment for {target_path} has been completed and displayed."
    except Exception as e:
        return f"Error assessing code using code_broker: {e}"
