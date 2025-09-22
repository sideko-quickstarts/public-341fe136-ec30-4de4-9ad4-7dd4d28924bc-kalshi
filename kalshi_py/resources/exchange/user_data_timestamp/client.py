import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class UserDataTimestampClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ExchangeUserDataTimestampListResponse:
        """
        Get User Data Timestamp

         There is typically a short delay before exchange events are reflected in the API endpoints. Whenever possible, combine API responses to PUT/POST/DELETE requests with websocket data to obtain the most accurate view of the exchange state. This endpoint provides an approximate indication of when the data from the following endpoints was last validated: GetBalance, GetOrder(s), GetFills, GetPositions

        GET /exchange/user_data_timestamp

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.exchange.user_data_timestamp.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/exchange/user_data_timestamp",
            cast_to=models.ExchangeUserDataTimestampListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncUserDataTimestampClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ExchangeUserDataTimestampListResponse:
        """
        Get User Data Timestamp

         There is typically a short delay before exchange events are reflected in the API endpoints. Whenever possible, combine API responses to PUT/POST/DELETE requests with websocket data to obtain the most accurate view of the exchange state. This endpoint provides an approximate indication of when the data from the following endpoints was last validated: GetBalance, GetOrder(s), GetFills, GetPositions

        GET /exchange/user_data_timestamp

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.exchange.user_data_timestamp.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/exchange/user_data_timestamp",
            cast_to=models.ExchangeUserDataTimestampListResponse,
            request_options=request_options or default_request_options(),
        )
