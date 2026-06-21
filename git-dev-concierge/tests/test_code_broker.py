import pytest
from unittest.mock import patch, MagicMock
from app.code_broker import assess_code

def test_assess_code_success():
    """Test assess_code success."""
    with patch("app.code_broker.read_file_content") as mock_read, \
         patch("app.code_broker.client") as mock_client:
        mock_read.return_value = "def hello(): print('world')"
        mock_response = MagicMock()
        mock_response.text = "Assessment: 90% correctness, 95% style."
        mock_client.models.generate_content.return_value = mock_response
        
        result = assess_code("test.py")
        assert "90% correctness" in result
        mock_client.models.generate_content.assert_called_once()
