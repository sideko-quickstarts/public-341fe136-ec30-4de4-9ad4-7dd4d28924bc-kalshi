import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class ConfirmClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def update(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Confirm Quote

         Endpoint for confirming a quote. This will start a timer for order execution

        PUT /communications/quotes/{quote_id}/confirm

        Args:
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.quotes.confirm.update(quote_id="string")
        ```
        """
        self._base_client.request(
            method="PUT",
            path=f"/communications/quotes/{quote_id}/confirm",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )


class AsyncConfirmClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def update(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Confirm Quote

         Endpoint for confirming a quote. This will start a timer for order execution

        PUT /communications/quotes/{quote_id}/confirm

        Args:
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.quotes.confirm.update(quote_id="string")
        ```
        """
        await self._base_client.request(
            method="PUT",
            path=f"/communications/quotes/{quote_id}/confirm",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )
