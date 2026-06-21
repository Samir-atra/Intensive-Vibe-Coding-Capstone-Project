# Copyright 2026 Google LLC
# Licensed under the Apache License, Version 2.0 (the "License");
# ... (rest of header)
import subprocess
import os

def list_files(path: str = ".") -> str:
    """Lists files in the repository."""
    try:
        files = subprocess.check_output(["ls", "-R", path], text=True)
        return f"Files in {path}:\n{files}"
    except subprocess.CalledProcessError as e:
        return f"Error listing files: {e}"

def read_file_content(file_path: str) -> str:
    """Reads the content of a file."""
    try:
        with open(file_path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file {file_path}: {e}"

def write_file_content(file_path: str, content: str) -> str:
    """Writes content to a file."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w") as f:
            f.write(content)
        return f"Successfully wrote to {file_path}"
    except Exception as e:
        return f"Error writing to {file_path}: {e}"

def run_git_command(command: str) -> str:
    """Runs a git command. Ensures non-interactive execution."""
    try:
        # Whitelist allowed commands
        allowed_commands = ["status", "diff", "log", "add", "commit", "push", "pull"]
        cmd_parts = command.split()
        if cmd_parts[0] not in allowed_commands:
            return f"Command '{cmd_parts[0]}' is not allowed."
            
        # Use env to ensure non-interactive git
        my_env = os.environ.copy()
        my_env["GIT_TERMINAL_PROMPT"] = "0"
        
        # Execute
        result = subprocess.check_output(["git"] + cmd_parts, text=True, env=my_env, stderr=subprocess.STDOUT)
        return f"Git output:\n{result}"
    except subprocess.CalledProcessError as e:
        return f"Git command failed: {e.output}"
    except Exception as e:
        return f"An error occurred: {e}"
