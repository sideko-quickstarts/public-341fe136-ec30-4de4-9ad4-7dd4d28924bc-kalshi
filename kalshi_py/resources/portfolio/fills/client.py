import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)


class FillsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioFillsListResponse:
        """
        Get Fills

         Endpoint for getting all fills for the member. A fill is when a trade you have is matched.

        GET /portfolio/fills

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to trades before a timestamp.
            min_ts: Restricts the response to trades after a timestamp.
            order_id: Restricts the response to trades related to a specific order.
            ticker: Restricts the response to trades in a specific market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.fills.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(order_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "order_id",
                to_encodable(item=order_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/portfolio/fills",
            query_params=_query,
            cast_to=models.PortfolioFillsListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncFillsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioFillsListResponse:
        """
        Get Fills

         Endpoint for getting all fills for the member. A fill is when a trade you have is matched.

        GET /portfolio/fills

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to trades before a timestamp.
            min_ts: Restricts the response to trades after a timestamp.
            order_id: Restricts the response to trades related to a specific order.
            ticker: Restricts the response to trades in a specific market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.fills.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(order_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "order_id",
                to_encodable(item=order_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/portfolio/fills",
            query_params=_query,
            cast_to=models.PortfolioFillsListResponse,
            request_options=request_options or default_request_options(),
        )
