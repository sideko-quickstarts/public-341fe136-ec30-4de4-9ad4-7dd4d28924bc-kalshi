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


class SettlementsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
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
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioSettlementsListResponse:
        """
        Get Settlements

         Endpoint for getting the member's settlements historical track.

        GET /portfolio/settlements

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Restricts the response to settlements in a single event.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to settlements before a timestamp.
            min_ts: Restricts the response to settlements after a timestamp.
            ticker: Restricts the response to settlements in a specific market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.settlements.list()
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
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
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
            path="/portfolio/settlements",
            query_params=_query,
            cast_to=models.PortfolioSettlementsListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncSettlementsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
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
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioSettlementsListResponse:
        """
        Get Settlements

         Endpoint for getting the member's settlements historical track.

        GET /portfolio/settlements

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Restricts the response to settlements in a single event.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to settlements before a timestamp.
            min_ts: Restricts the response to settlements after a timestamp.
            ticker: Restricts the response to settlements in a specific market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.settlements.list()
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
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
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
            path="/portfolio/settlements",
            query_params=_query,
            cast_to=models.PortfolioSettlementsListResponse,
            request_options=request_options or default_request_options(),
        )
