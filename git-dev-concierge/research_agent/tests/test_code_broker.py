import pytest
from unittest.mock import patch, AsyncMock
from app.code_broker import assess_code

@pytest.mark.asyncio
async def test_assess_code_success():
    """Test assess_code success."""
    with patch("app.code_broker.run_code_assessment", new_callable=AsyncMock) as mock_run:
        # Since it's async, use AsyncMock
        mock_run.return_value = None  # The function doesn't return anything
        
        result = await assess_code("test.py")
        assert "completed and displayed" in result
        mock_run.assert_called_once_with("test.py")
