import typing

from kalshi_py.resources.communications.quotes.accept import (
    AcceptClient,
    AsyncAcceptClient,
)
from kalshi_py.resources.communications.quotes.confirm import (
    AsyncConfirmClient,
    ConfirmClient,
)
from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class QuotesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.accept = AcceptClient(base_client=self._base_client)
        self.confirm = ConfirmClient(base_client=self._base_client)

    def delete(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Quote

         Endpoint for deleting a quote, which means it can no longer be accepted.

        DELETE /communications/quotes/{quote_id}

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
        client.communications.quotes.delete(quote_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/communications/quotes/{quote_id}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsQuotesListResponse:
        """
        Get Quotes

         Endpoint for getting quotes

        GET /communications/quotes

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.quotes.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/communications/quotes",
            cast_to=models.CommunicationsQuotesListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsQuotesGetResponse:
        """
        Get Quote

         Endpoint for getting a particular quote

        GET /communications/quotes/{quote_id}

        Args:
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.quotes.get(quote_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/communications/quotes/{quote_id}",
            cast_to=models.CommunicationsQuotesGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        no_bid: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rest_remainder: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rfq_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_bid: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.CommunicationsQuotesCreateResponse:
        """
        Create Quote

         Endpoint for creating a quote in response to an RFQ

        POST /communications/quotes

        Args:
            no_bid: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            rest_remainder: Whether to rest the remainder of the quote after execution.
            rfq_id: str
            yes_bid: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.quotes.create(no_bid="0.2300", yes_bid="0.2300")
        ```
        """
        _json = to_encodable(
            item={
                "no_bid": no_bid,
                "rest_remainder": rest_remainder,
                "rfq_id": rfq_id,
                "yes_bid": yes_bid,
            },
            dump_with=params._SerializerCommunicationsQuotesCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/communications/quotes",
            json=_json,
            cast_to=models.CommunicationsQuotesCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncQuotesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.accept = AsyncAcceptClient(base_client=self._base_client)
        self.confirm = AsyncConfirmClient(base_client=self._base_client)

    async def delete(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Quote

         Endpoint for deleting a quote, which means it can no longer be accepted.

        DELETE /communications/quotes/{quote_id}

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
        await client.communications.quotes.delete(quote_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/communications/quotes/{quote_id}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsQuotesListResponse:
        """
        Get Quotes

         Endpoint for getting quotes

        GET /communications/quotes

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.quotes.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/communications/quotes",
            cast_to=models.CommunicationsQuotesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, quote_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsQuotesGetResponse:
        """
        Get Quote

         Endpoint for getting a particular quote

        GET /communications/quotes/{quote_id}

        Args:
            quote_id: Quote ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.quotes.get(quote_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/communications/quotes/{quote_id}",
            cast_to=models.CommunicationsQuotesGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        no_bid: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rest_remainder: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rfq_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_bid: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.CommunicationsQuotesCreateResponse:
        """
        Create Quote

         Endpoint for creating a quote in response to an RFQ

        POST /communications/quotes

        Args:
            no_bid: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            rest_remainder: Whether to rest the remainder of the quote after execution.
            rfq_id: str
            yes_bid: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.quotes.create(no_bid="0.2300", yes_bid="0.2300")
        ```
        """
        _json = to_encodable(
            item={
                "no_bid": no_bid,
                "rest_remainder": rest_remainder,
                "rfq_id": rfq_id,
                "yes_bid": yes_bid,
            },
            dump_with=params._SerializerCommunicationsQuotesCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/communications/quotes",
            json=_json,
            cast_to=models.CommunicationsQuotesCreateResponse,
            request_options=request_options or default_request_options(),
        )
