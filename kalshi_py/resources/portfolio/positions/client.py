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


class PositionsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        count_filter: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        settlement_status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioPositionsListResponse:
        """
        Get Positions

         Endpoint for getting all market positions for the member.

        GET /portfolio/positions

        Args:
            count_filter: Restricts the positions to those with any of following fields with non-zero values, as a comma separated list. The following values are accepted: position, total_traded, resting_order_count
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Event ticker of desired positions.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            settlement_status: Settlement status of the markets to return. Defaults to unsettled.
            ticker: Ticker of desired positions.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.positions.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(count_filter, type_utils.NotGiven):
            encode_query_param(
                _query,
                "count_filter",
                to_encodable(item=count_filter, dump_with=str),
                style="form",
                explode=True,
            )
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
        if not isinstance(settlement_status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "settlement_status",
                to_encodable(item=settlement_status, dump_with=str),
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
            path="/portfolio/positions",
            query_params=_query,
            cast_to=models.PortfolioPositionsListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncPositionsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        count_filter: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        settlement_status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioPositionsListResponse:
        """
        Get Positions

         Endpoint for getting all market positions for the member.

        GET /portfolio/positions

        Args:
            count_filter: Restricts the positions to those with any of following fields with non-zero values, as a comma separated list. The following values are accepted: position, total_traded, resting_order_count
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Event ticker of desired positions.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            settlement_status: Settlement status of the markets to return. Defaults to unsettled.
            ticker: Ticker of desired positions.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.positions.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(count_filter, type_utils.NotGiven):
            encode_query_param(
                _query,
                "count_filter",
                to_encodable(item=count_filter, dump_with=str),
                style="form",
                explode=True,
            )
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
        if not isinstance(settlement_status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "settlement_status",
                to_encodable(item=settlement_status, dump_with=str),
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
            path="/portfolio/positions",
            query_params=_query,
            cast_to=models.PortfolioPositionsListResponse,
            request_options=request_options or default_request_options(),
        )
