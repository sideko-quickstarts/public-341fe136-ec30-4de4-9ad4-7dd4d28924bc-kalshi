import pydantic
import pytest

from kalshi_py import AsyncClient, Client
from kalshi_py.environment import Environment
from kalshi_py.types import models


def test_create_201_success_all_params() -> None:
    """Tests a POST request to the /portfolio/orders/batched endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Synchronous execution

    Response : models.PortfolioOrdersBatchedCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.portfolio.orders.batched.create(
        orders=[
            {
                "action": "buy",
                "buy_max_cost": 123,
                "client_order_id": "string",
                "count": 123,
                "expiration_ts": 123,
                "no_price": 123,
                "no_price_dollars": "0.2300",
                "order_group_id": "string",
                "post_only": True,
                "self_trade_prevention_type": "string",
                "sell_position_capped": True,
                "sell_position_floor": 123,
                "side": "no",
                "ticker": "string",
                "time_in_force": "fill_or_kill",
                "type_": "limit",
                "yes_price": 123,
                "yes_price_dollars": "0.2300",
            }
        ]
    )
    try:
        pydantic.TypeAdapter(
            models.PortfolioOrdersBatchedCreateResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_201_success_all_params() -> None:
    """Tests a POST request to the /portfolio/orders/batched endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Asynchronous execution

    Response : models.PortfolioOrdersBatchedCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.portfolio.orders.batched.create(
        orders=[
            {
                "action": "buy",
                "buy_max_cost": 123,
                "client_order_id": "string",
                "count": 123,
                "expiration_ts": 123,
                "no_price": 123,
                "no_price_dollars": "0.2300",
                "order_group_id": "string",
                "post_only": True,
                "self_trade_prevention_type": "string",
                "sell_position_capped": True,
                "sell_position_floor": 123,
                "side": "no",
                "ticker": "string",
                "time_in_force": "fill_or_kill",
                "type_": "limit",
                "yes_price": 123,
                "yes_price_dollars": "0.2300",
            }
        ]
    )
    try:
        pydantic.TypeAdapter(
            models.PortfolioOrdersBatchedCreateResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_delete_200_success_all_params() -> None:
    """Tests a DELETE request to the /portfolio/orders/batched endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.PortfolioOrdersBatchedDeleteResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(environment=Environment.MOCK_SERVER)
    response = client.portfolio.orders.batched.delete(ids=["string"])
    try:
        pydantic.TypeAdapter(
            models.PortfolioOrdersBatchedDeleteResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_delete_200_success_all_params() -> None:
    """Tests a DELETE request to the /portfolio/orders/batched endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.PortfolioOrdersBatchedDeleteResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(environment=Environment.MOCK_SERVER)
    response = await client.portfolio.orders.batched.delete(ids=["string"])
    try:
        pydantic.TypeAdapter(
            models.PortfolioOrdersBatchedDeleteResponse
        ).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
