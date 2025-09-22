import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class IdClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsIdListResponse:
        """
        Get Communications ID

         Endpoint for getting the communications ID of the logged-in user.

        GET /communications/id

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.id.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/communications/id",
            cast_to=models.CommunicationsIdListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncIdClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsIdListResponse:
        """
        Get Communications ID

         Endpoint for getting the communications ID of the logged-in user.

        GET /communications/id

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.id.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/communications/id",
            cast_to=models.CommunicationsIdListResponse,
            request_options=request_options or default_request_options(),
        )
