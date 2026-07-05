import os
import json
from pathlib import Path

def read_repo_code(repo_path: str, max_chars: int = 100000) -> str:
    """Reads all relevant code files from the repository, with safety limits."""
    content = ""
    print(f"DEBUG: Starting repository traversal: {repo_path}")
    for root, dirs, files in os.walk(repo_path):
        # Skip hidden directories like .git or node_modules
        if any(part.startswith('.') for part in Path(root).parts) or 'node_modules' in root or 'venv' in root:
            continue
        for file in files:
            # If we've reached the character limit, stop reading to prevent quota issues
            if len(content) >= max_chars:
                print("DEBUG: Reached character limit.")
                break
                
            file_path = os.path.join(root, file)
            # Skip large datasets or binary files
            if os.path.getsize(file_path) > 1000000: # Skip files > 1MB
                continue
                
            if file.endswith(('.py', '.md')):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        file_content = f.read()
                        # Truncate extremely large single files
                        if len(file_content) > 30000:
                            file_content = file_content[:30000] + "\n...[TRUNCATED]...\n"
                        print(f"DEBUG: Reading {file_path}")
                        content += f"\n--- {file_path} ---\n"
                        content += file_content
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
            elif file.endswith('.ipynb'):
                try:
                    print(f"DEBUG: Reading notebook {file_path}")
                    content += f"\n--- {file_path} ---\n"
                    # Only read slimmed version
                    content += read_jupyter_notebook(file_path)
                except Exception as e:
                    print(f"Error reading notebook {file_path}: {e}")
                    
    # Hard limit on total content
    if len(content) > max_chars:
        content = content[:max_chars] + "\n...[REPOSITORY CONTENT TRUNCATED TO STAY WITHIN QUOTA]...\n"
    return content

def read_project_notes(notes_dir: str) -> str:
    """Reads project notes and documentation."""
    content = ""
    notes_path = Path(notes_dir)
    if notes_path.exists():
        for file in notes_path.glob("*.txt"):
            with open(file, 'r', encoding='utf-8') as f:
                content += f"\n--- {file.name} ---\n"
                content += f.read()
    return content

def read_jupyter_notebook(notebook_path: str) -> str:
    """Reads a Jupyter notebook (.ipynb) file, extracting only cell sources (discarding heavy outputs/images).
    
    Args:
        notebook_path: The path to the Jupyter notebook file.
        
    Returns:
        A JSON string containing only cell types and sources, or an error message.
    """
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            notebook_data = json.load(f)
            
        # Extract only relevant cell data, completely omitting outputs and metadata
        slim_cells = []
        for cell in notebook_data.get('cells', []):
            slim_cells.append({
                "cell_type": cell.get('cell_type'),
                "source": cell.get('source', [])
            })
            
        return json.dumps({"cells": slim_cells}, indent=2)
    except Exception as e:
        return json.dumps({"error": f"Error reading notebook {notebook_path}: {str(e)}"})


