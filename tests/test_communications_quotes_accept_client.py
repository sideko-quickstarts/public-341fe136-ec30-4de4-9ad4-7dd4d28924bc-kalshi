import pytest

from kalshi_py import AsyncClient, Client
from kalshi_py.environment import Environment


def test_update_204_success_all_params() -> None:
    """Tests a PUT request to the /communications/quotes/{quote_id}/accept endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Synchronous execution

    Empty response expected

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.communications.quotes.accept.update(
        quote_id="string", accepted_side="no"
    )
    assert response is None


@pytest.mark.asyncio
async def test_await_update_204_success_all_params() -> None:
    """Tests a PUT request to the /communications/quotes/{quote_id}/accept endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Asynchronous execution

    Empty response expected

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.communications.quotes.accept.update(
        quote_id="string", accepted_side="no"
    )
    assert response is None
