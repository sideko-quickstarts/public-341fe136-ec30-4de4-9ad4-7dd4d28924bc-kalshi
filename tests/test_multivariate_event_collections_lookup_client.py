import pydantic
import pytest

from kalshi_py import AsyncClient, Client
from kalshi_py.environment import Environment
from kalshi_py.types import models


def test_update_200_success_all_params() -> None:
    """Tests a PUT request to the /multivariate_event_collections/{collection_ticker}/lookup endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.MultivariateEventCollectionsLookupUpdateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.multivariate_event_collections.lookup.update(
        collection_ticker="string",
        selected_markets=[
            {"event_ticker": "string", "market_ticker": "string", "side": "no"}
        ],
    )
    try:
        pydantic.TypeAdapter(
            models.MultivariateEventCollectionsLookupUpdateResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_update_200_success_all_params() -> None:
    """Tests a PUT request to the /multivariate_event_collections/{collection_ticker}/lookup endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.MultivariateEventCollectionsLookupUpdateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.multivariate_event_collections.lookup.update(
        collection_ticker="string",
        selected_markets=[
            {"event_ticker": "string", "market_ticker": "string", "side": "no"}
        ],
    )
    try:
        pydantic.TypeAdapter(
            models.MultivariateEventCollectionsLookupUpdateResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params() -> None:
    """Tests a GET request to the /multivariate_event_collections/{collection_ticker}/lookup endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.MultivariateEventCollectionsLookupListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.multivariate_event_collections.lookup.list(
        collection_ticker="string"
    )
    try:
        pydantic.TypeAdapter(
            models.MultivariateEventCollectionsLookupListResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params() -> None:
    """Tests a GET request to the /multivariate_event_collections/{collection_ticker}/lookup endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.MultivariateEventCollectionsLookupListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.multivariate_event_collections.lookup.list(
        collection_ticker="string"
    )
    try:
        pydantic.TypeAdapter(
            models.MultivariateEventCollectionsLookupListResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
