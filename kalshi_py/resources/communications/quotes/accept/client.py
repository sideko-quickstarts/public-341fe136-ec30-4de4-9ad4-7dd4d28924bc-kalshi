import typing
import typing_extensions

from kalshi_py.types import params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class AcceptClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def update(
        self,
        *,
        quote_id: str,
        accepted_side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Accept Quote

         Endpoint for accepting a quote. This will require the quoter to confirm

        PUT /communications/quotes/{quote_id}/accept

        Args:
            accepted_side: The side of the quote to accept (yes or no).
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.quotes.accept.update(quote_id="string")
        ```
        """
        _json = to_encodable(
            item={"accepted_side": accepted_side},
            dump_with=params._SerializerCommunicationsQuotesAcceptUpdateBody,
        )
        self._base_client.request(
            method="PUT",
            path=f"/communications/quotes/{quote_id}/accept",
            json=_json,
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )


class AsyncAcceptClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def update(
        self,
        *,
        quote_id: str,
        accepted_side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Accept Quote

         Endpoint for accepting a quote. This will require the quoter to confirm

        PUT /communications/quotes/{quote_id}/accept

        Args:
            accepted_side: The side of the quote to accept (yes or no).
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.quotes.accept.update(quote_id="string")
        ```
        """
        _json = to_encodable(
            item={"accepted_side": accepted_side},
            dump_with=params._SerializerCommunicationsQuotesAcceptUpdateBody,
        )
        await self._base_client.request(
            method="PUT",
            path=f"/communications/quotes/{quote_id}/accept",
            json=_json,
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )
