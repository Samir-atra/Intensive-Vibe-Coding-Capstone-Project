import os
import re
import shutil
import tempfile
import asyncio
from typing import Dict, Union

def read_file(file_path: str) -> str:
    """Reads and returns file content with error handling."""
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def read_directory_files(directory_path: str) -> Dict[str, str]:
    """Recursively reads all files in a directory, excluding .git."""
    if not os.path.isdir(directory_path):
        return {"error": f"Error: Directory not found at {directory_path}"}
    
    file_contents = {}
    for root, _, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)
            if '.git' in file_path.split(os.sep):
                continue
            file_contents[file_path] = read_file(file_path)
    return file_contents

async def read_github_repository(repo_url: str) -> Dict[str, Union[Dict, str]]:
    """Clones a GitHub repository and reads all its files."""
    if not re.match(r"https://github\.com/([^/]+)/([^/]+)", repo_url):
        return {"error": "Invalid GitHub repository URL provided."}

    temp_dir = tempfile.mkdtemp()
    try:
        command = f"git clone --depth 1 {repo_url} ."
        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=temp_dir
        )
        _, stderr = await process.communicate()

        if process.returncode != 0:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
            return {"error": f"Failed to clone repository. Error: {stderr.decode()}"}

        file_contents = read_directory_files(temp_dir)
        return {"file_contents": file_contents, "temp_dir": temp_dir}
    except Exception as e:
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return {"error": f"An unexpected error occurred: {e}"}

def cleanup_temp_directory(directory_path: str) -> Dict[str, str]:
    """Safely removes a temporary directory and its contents."""
    if not os.path.isdir(directory_path):
        return {"error": f"Error: Directory not found at {directory_path}"}
    try:
        shutil.rmtree(directory_path)
        return {"success": f"Successfully removed directory: {directory_path}"}
    except Exception as e:
        return {"error": f"Error removing directory {directory_path}: {e}"}

async def get_linting_score(path: str) -> Dict[str, Union[float, str]]:
    """Runs pylint and returns a quality score (0-100%)."""
    if not os.path.exists(path):
        return {"error": f"Path not found: {path}"}
    
    try:
        # Run pylint as a subprocess
        process = await asyncio.create_subprocess_shell(
            f"pylint {path}",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, _ = await process.communicate()
        output = stdout.decode()
        
        # Use regex to find the score in the output (e.g., 9.55/10)
        match = re.search(r"Your code has been rated at (-?[\d.]+)/10", output)
        if match:
            score = float(match.group(1))
            # Convert 0-10 score to 0-100%
            return {"score_percentage": score * 10, "raw_output": output[:500] + "..."}
        
        return {"error": "Could not extract pylint score from output.", "raw_output": output[:500]}
    except Exception as e:
        return {"error": f"Error running pylint: {e}"}
