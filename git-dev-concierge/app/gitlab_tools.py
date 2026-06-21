# Copyright 2026 Google LLC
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

import os
import gitlab
from app.github_tools import run_git_command

def _get_gitlab_client():
    """Returns a configured GitLab client."""
    url = os.environ.get("GITLAB_URL", "https://gitlab.com")
    token = os.environ.get("GITLAB_TOKEN")
    if not token:
        raise ValueError("GITLAB_TOKEN environment variable not set")
    return gitlab.Gitlab(url, private_token=token)

def list_gitlab_projects() -> str:
    """Lists projects available in GitLab."""
    try:
        gl = _get_gitlab_client()
        projects = gl.projects.list(owned=True, as_list=True)
        return "\n".join([f"{p.name} (ID: {p.id})" for p in projects])
    except Exception as e:
        return f"Error listing GitLab projects: {e}"

def read_gitlab_file(project_id: int, file_path: str, ref: str = "main") -> str:
    """Reads the content of a file from a GitLab project repository."""
    try:
        gl = _get_gitlab_client()
        project = gl.projects.get(project_id)
        f = project.files.get(file_path=file_path, ref=ref)
        return f.decode().decode("utf-8")
    except Exception as e:
        return f"Error reading file {file_path} from project {project_id}: {e}"

# Re-exporting run_git_command for consistency
__all__ = ["list_gitlab_projects", "read_gitlab_file", "run_git_command"]
