import pydantic
import pytest

from kalshi_py import AsyncClient, Client
from kalshi_py.environment import Environment
from kalshi_py.types import models


def test_create_200_success_all_params() -> None:
    """Tests a POST request to the /portfolio/orders/{order_id}/amend endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.PortfolioOrdersAmendCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.portfolio.orders.amend.create(
        order_id="string",
        action="buy",
        client_order_id="string",
        count=123,
        no_price=123,
        no_price_dollars="0.2300",
        side="no",
        ticker="string",
        updated_client_order_id="string",
        yes_price=123,
        yes_price_dollars="0.2300",
    )
    try:
        pydantic.TypeAdapter(models.PortfolioOrdersAmendCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params() -> None:
    """Tests a POST request to the /portfolio/orders/{order_id}/amend endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.PortfolioOrdersAmendCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.portfolio.orders.amend.create(
        order_id="string",
        action="buy",
        client_order_id="string",
        count=123,
        no_price=123,
        no_price_dollars="0.2300",
        side="no",
        ticker="string",
        updated_client_order_id="string",
        yes_price=123,
        yes_price_dollars="0.2300",
    )
    try:
        pydantic.TypeAdapter(models.PortfolioOrdersAmendCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
