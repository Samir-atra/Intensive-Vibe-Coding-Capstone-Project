import pytest
from unittest.mock import patch, MagicMock
from app.gitlab_tools import list_gitlab_projects

def test_list_gitlab_projects_success():
    """Test listing gitlab projects success."""
    with patch("app.gitlab_tools._get_gitlab_client") as mock_get_client:
        mock_client = MagicMock()
        mock_project = MagicMock()
        mock_project.name = "test-project"
        mock_project.id = 123
        mock_client.projects.list.return_value = [mock_project]
        mock_get_client.return_value = mock_client
        
        result = list_gitlab_projects()
        assert "test-project (ID: 123)" in result

def test_list_gitlab_projects_failure():
    """Test listing gitlab projects failure."""
    with patch("app.gitlab_tools._get_gitlab_client") as mock_get_client:
        mock_get_client.side_effect = Exception("Auth error")
        
        result = list_gitlab_projects()
        assert "Error listing GitLab projects" in result
