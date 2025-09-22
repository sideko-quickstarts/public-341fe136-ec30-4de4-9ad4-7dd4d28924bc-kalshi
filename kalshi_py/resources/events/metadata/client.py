import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class MetadataClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        event_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsMetadataListResponse:
        """
        Get Event Metadata

         Endpoint for getting metadata about an event by its ticker.  Returns only the metadata information for an event.

        GET /events/{event_ticker}/metadata

        Args:
            event_ticker: Event ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.events.metadata.list(event_ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/events/{event_ticker}/metadata",
            cast_to=models.EventsMetadataListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncMetadataClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        event_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsMetadataListResponse:
        """
        Get Event Metadata

         Endpoint for getting metadata about an event by its ticker.  Returns only the metadata information for an event.

        GET /events/{event_ticker}/metadata

        Args:
            event_ticker: Event ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.events.metadata.list(event_ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/events/{event_ticker}/metadata",
            cast_to=models.EventsMetadataListResponse,
            request_options=request_options or default_request_options(),
        )
