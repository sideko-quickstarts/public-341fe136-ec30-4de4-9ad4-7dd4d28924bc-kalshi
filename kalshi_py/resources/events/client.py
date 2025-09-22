import typing

from kalshi_py.resources.events.candlesticks import (
    AsyncCandlesticksClient,
    CandlesticksClient,
)
from kalshi_py.resources.events.metadata import AsyncMetadataClient, MetadataClient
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


class EventsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.metadata = MetadataClient(base_client=self._base_client)
        self.candlesticks = CandlesticksClient(base_client=self._base_client)

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        series_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        with_nested_markets: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsListResponse:
        """
        Get Events

         Endpoint for getting data about all events.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-200, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /events

        Args:
            cursor: Parameter to specify the pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            limit: Parameter to specify the number of results per page. Defaults to 100. Maximum value is 200.
            min_close_ts: Filter events with at least one market with close timestamp greater than this Unix timestamp (in seconds).
            series_ticker: Filter events by series ticker. Returns only events belonging to the specified series.
            status: Filter by event status. Possible values: 'open', 'closed', 'settled'. Leave empty to return events with any status.
            with_nested_markets: Parameter to specify if nested markets should be included in the response. When true, each event will include a 'markets' field containing a list of Market objects associated with that event.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.events.list()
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
        if not isinstance(min_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_close_ts",
                to_encodable(item=min_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(series_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "series_ticker",
                to_encodable(item=series_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(with_nested_markets, type_utils.NotGiven):
            encode_query_param(
                _query,
                "with_nested_markets",
                to_encodable(item=with_nested_markets, dump_with=bool),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/events",
            query_params=_query,
            cast_to=models.EventsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        event_ticker: str,
        with_nested_markets: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsGetResponse:
        """
        Get Event

         Endpoint for getting data about an event by its ticker.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.

        GET /events/{event_ticker}

        Args:
            with_nested_markets: If true, markets are included within the event object. If false (default), markets are returned as a separate top-level field in the response.
            event_ticker: Event ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.events.get(event_ticker="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(with_nested_markets, type_utils.NotGiven):
            encode_query_param(
                _query,
                "with_nested_markets",
                to_encodable(item=with_nested_markets, dump_with=bool),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/events/{event_ticker}",
            query_params=_query,
            cast_to=models.EventsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncEventsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.metadata = AsyncMetadataClient(base_client=self._base_client)
        self.candlesticks = AsyncCandlesticksClient(base_client=self._base_client)

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        series_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        with_nested_markets: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsListResponse:
        """
        Get Events

         Endpoint for getting data about all events.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-200, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /events

        Args:
            cursor: Parameter to specify the pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            limit: Parameter to specify the number of results per page. Defaults to 100. Maximum value is 200.
            min_close_ts: Filter events with at least one market with close timestamp greater than this Unix timestamp (in seconds).
            series_ticker: Filter events by series ticker. Returns only events belonging to the specified series.
            status: Filter by event status. Possible values: 'open', 'closed', 'settled'. Leave empty to return events with any status.
            with_nested_markets: Parameter to specify if nested markets should be included in the response. When true, each event will include a 'markets' field containing a list of Market objects associated with that event.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.events.list()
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
        if not isinstance(min_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_close_ts",
                to_encodable(item=min_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(series_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "series_ticker",
                to_encodable(item=series_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(with_nested_markets, type_utils.NotGiven):
            encode_query_param(
                _query,
                "with_nested_markets",
                to_encodable(item=with_nested_markets, dump_with=bool),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/events",
            query_params=_query,
            cast_to=models.EventsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        event_ticker: str,
        with_nested_markets: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.EventsGetResponse:
        """
        Get Event

         Endpoint for getting data about an event by its ticker.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.

        GET /events/{event_ticker}

        Args:
            with_nested_markets: If true, markets are included within the event object. If false (default), markets are returned as a separate top-level field in the response.
            event_ticker: Event ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.events.get(event_ticker="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(with_nested_markets, type_utils.NotGiven):
            encode_query_param(
                _query,
                "with_nested_markets",
                to_encodable(item=with_nested_markets, dump_with=bool),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/events/{event_ticker}",
            query_params=_query,
            cast_to=models.EventsGetResponse,
            request_options=request_options or default_request_options(),
        )
