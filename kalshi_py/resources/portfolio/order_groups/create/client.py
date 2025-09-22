import typing

from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class CreateClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        contracts_limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrderGroupsCreateCreateResponse:
        """
        Create Order Group

         Creates a new order group with a contracts limit. When the limit is hit, all orders in the group are cancelled and no new orders can be placed until reset.

        POST /portfolio/order_groups/create

        Args:
            contracts_limit: Specifies the maximum number of contracts that can be matched within this group.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.order_groups.create.create()
        ```
        """
        _json = to_encodable(
            item={"contracts_limit": contracts_limit},
            dump_with=params._SerializerPortfolioOrderGroupsCreateCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/portfolio/order_groups/create",
            json=_json,
            cast_to=models.PortfolioOrderGroupsCreateCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncCreateClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        contracts_limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrderGroupsCreateCreateResponse:
        """
        Create Order Group

         Creates a new order group with a contracts limit. When the limit is hit, all orders in the group are cancelled and no new orders can be placed until reset.

        POST /portfolio/order_groups/create

        Args:
            contracts_limit: Specifies the maximum number of contracts that can be matched within this group.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.order_groups.create.create()
        ```
        """
        _json = to_encodable(
            item={"contracts_limit": contracts_limit},
            dump_with=params._SerializerPortfolioOrderGroupsCreateCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/portfolio/order_groups/create",
            json=_json,
            cast_to=models.PortfolioOrderGroupsCreateCreateResponse,
            request_options=request_options or default_request_options(),
        )
