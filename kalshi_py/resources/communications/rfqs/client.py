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


class RfqsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self, *, rfq_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete RFQ

         Endpoint for deleting an RFQ by ID

        DELETE /communications/rfqs/{rfq_id}

        Args:
            rfq_id: RFQ ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.rfqs.delete(rfq_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/communications/rfqs/{rfq_id}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsRfqsListResponse:
        """
        Get RFQs

         Endpoint for getting RFQs

        GET /communications/rfqs

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.rfqs.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/communications/rfqs",
            cast_to=models.CommunicationsRfqsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, rfq_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsRfqsGetResponse:
        """
        Get RFQ

         Endpoint for getting a single RFQ by id

        GET /communications/rfqs/{rfq_id}

        Args:
            rfq_id: RFQ ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.rfqs.get(rfq_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/communications/rfqs/{rfq_id}",
            cast_to=models.CommunicationsRfqsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        contracts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        market_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rest_remainder: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        target_cost_centi_cents: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.CommunicationsRfqsCreateResponse:
        """
        Create RFQ

         Endpoint for creating a new RFQ

        POST /communications/rfqs

        Args:
            contracts: The number of contracts for the RFQ.
            market_ticker: The ticker of the market for which to create an RFQ.
            rest_remainder: Whether to rest the remainder of the RFQ after execution.
            target_cost_centi_cents: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.communications.rfqs.create()
        ```
        """
        _json = to_encodable(
            item={
                "contracts": contracts,
                "market_ticker": market_ticker,
                "rest_remainder": rest_remainder,
                "target_cost_centi_cents": target_cost_centi_cents,
            },
            dump_with=params._SerializerCommunicationsRfqsCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/communications/rfqs",
            json=_json,
            cast_to=models.CommunicationsRfqsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncRfqsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self, *, rfq_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete RFQ

         Endpoint for deleting an RFQ by ID

        DELETE /communications/rfqs/{rfq_id}

        Args:
            rfq_id: RFQ ID
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.rfqs.delete(rfq_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/communications/rfqs/{rfq_id}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsRfqsListResponse:
        """
        Get RFQs

         Endpoint for getting RFQs

        GET /communications/rfqs

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.rfqs.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/communications/rfqs",
            cast_to=models.CommunicationsRfqsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, rfq_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CommunicationsRfqsGetResponse:
        """
        Get RFQ

         Endpoint for getting a single RFQ by id

        GET /communications/rfqs/{rfq_id}

        Args:
            rfq_id: RFQ ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.rfqs.get(rfq_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/communications/rfqs/{rfq_id}",
            cast_to=models.CommunicationsRfqsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        contracts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        market_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rest_remainder: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        target_cost_centi_cents: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.CommunicationsRfqsCreateResponse:
        """
        Create RFQ

         Endpoint for creating a new RFQ

        POST /communications/rfqs

        Args:
            contracts: The number of contracts for the RFQ.
            market_ticker: The ticker of the market for which to create an RFQ.
            rest_remainder: Whether to rest the remainder of the RFQ after execution.
            target_cost_centi_cents: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.communications.rfqs.create()
        ```
        """
        _json = to_encodable(
            item={
                "contracts": contracts,
                "market_ticker": market_ticker,
                "rest_remainder": rest_remainder,
                "target_cost_centi_cents": target_cost_centi_cents,
            },
            dump_with=params._SerializerCommunicationsRfqsCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/communications/rfqs",
            json=_json,
            cast_to=models.CommunicationsRfqsCreateResponse,
            request_options=request_options or default_request_options(),
        )
