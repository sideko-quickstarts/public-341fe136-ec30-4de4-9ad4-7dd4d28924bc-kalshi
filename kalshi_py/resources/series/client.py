import typing

from kalshi_py.resources.series.markets import AsyncMarketsClient, MarketsClient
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


class SeriesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.markets = MarketsClient(base_client=self._base_client)

    def list(
        self,
        *,
        category: str,
        include_product_metadata: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        tags: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesListResponse:
        """
        Get Series List

         Endpoint for getting data about multiple series with specified filters.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). This endpoint allows you to browse and discover available series templates by category.

        GET /series

        Args:
            include_product_metadata: Include additional product metadata in the response for each series.
            tags: Comma separated list of tags to filter series by. If specified, only series containing at least one of these tags will be returned.
            category: Filter series by category. Returns only series belonging to the specified category.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.series.list(category="string")
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "category",
            to_encodable(item=category, dump_with=str),
            style="form",
            explode=True,
        )
        if not isinstance(include_product_metadata, type_utils.NotGiven):
            encode_query_param(
                _query,
                "include_product_metadata",
                to_encodable(item=include_product_metadata, dump_with=bool),
                style="form",
                explode=True,
            )
        if not isinstance(tags, type_utils.NotGiven):
            encode_query_param(
                _query,
                "tags",
                to_encodable(item=tags, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/series",
            query_params=_query,
            cast_to=models.SeriesListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        series_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesGetResponse:
        """
        Get Series

         Endpoint for getting data about a specific series by its ticker.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). Series define the structure, settlement sources, and metadata that will be applied to each recurring event instance within that series.

        GET /series/{series_ticker}

        Args:
            series_ticker: Series ticker - unique identifier for the specific series
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.series.get(series_ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/series/{series_ticker}",
            cast_to=models.SeriesGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncSeriesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.markets = AsyncMarketsClient(base_client=self._base_client)

    async def list(
        self,
        *,
        category: str,
        include_product_metadata: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        tags: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesListResponse:
        """
        Get Series List

         Endpoint for getting data about multiple series with specified filters.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). This endpoint allows you to browse and discover available series templates by category.

        GET /series

        Args:
            include_product_metadata: Include additional product metadata in the response for each series.
            tags: Comma separated list of tags to filter series by. If specified, only series containing at least one of these tags will be returned.
            category: Filter series by category. Returns only series belonging to the specified category.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.series.list(category="string")
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "category",
            to_encodable(item=category, dump_with=str),
            style="form",
            explode=True,
        )
        if not isinstance(include_product_metadata, type_utils.NotGiven):
            encode_query_param(
                _query,
                "include_product_metadata",
                to_encodable(item=include_product_metadata, dump_with=bool),
                style="form",
                explode=True,
            )
        if not isinstance(tags, type_utils.NotGiven):
            encode_query_param(
                _query,
                "tags",
                to_encodable(item=tags, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/series",
            query_params=_query,
            cast_to=models.SeriesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        series_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesGetResponse:
        """
        Get Series

         Endpoint for getting data about a specific series by its ticker.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). Series define the structure, settlement sources, and metadata that will be applied to each recurring event instance within that series.

        GET /series/{series_ticker}

        Args:
            series_ticker: Series ticker - unique identifier for the specific series
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.series.get(series_ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/series/{series_ticker}",
            cast_to=models.SeriesGetResponse,
            request_options=request_options or default_request_options(),
        )
