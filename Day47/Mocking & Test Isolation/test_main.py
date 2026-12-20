from main import fetch_data
import pytest
from unittest.mock import patch, Mock


# Test 1: Mocking API failures with patch
def test_fetch_data_timeout():

    # Patch requests.get where main.py uses it
    with patch("main.requests.get") as mock_get:

        # Make requests.get() raise TimeoutError
        mock_get.side_effect = TimeoutError("API timeout")

        # Verify fetch_data() raises TimeoutError
        with pytest.raises(TimeoutError, match="API timeout"):
            fetch_data()

        # Verify API was called exactly once
        mock_get.assert_called_once()


# Test 2: Verify transaction count
def test_transaction_count():

    with patch("main.requests.get") as mock_get:

        # Configure mock API response
        mock_get.return_value.json.return_value = {
            "transactions": [100, 200, 300]
        }

        # Call the function
        result = fetch_data()

        # Verify transaction count
        assert len(result["transactions"]) == 3


# Fixture: Create reusable mock API client
@pytest.fixture
def mock_api_client():

    # Create mock
    mock_client = Mock()

    # Configure return value
    mock_client.get.return_value = {
        "transactions": [100, 200, 300]
    }

    # Return mock
    return mock_client


# Test 3: Verify API called exactly once
def test_api_called_once(mock_api_client):

    # Call mocked API
    result = mock_api_client.get()

    # Verify API was called exactly once
    mock_api_client.get.assert_called_once()

    # Verify response
    assert len(result["transactions"]) == 3