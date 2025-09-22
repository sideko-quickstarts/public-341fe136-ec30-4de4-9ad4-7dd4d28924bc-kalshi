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


class MilestonesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        limit: int,
        category: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        competition: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        minimum_start_date: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        related_event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MilestonesListResponse:
        """
        Get Milestones

         Endpoint for getting data about milestones with optional filtering.

        GET /milestones

        Args:
            category: Filter by milestone category
            competition: Filter by competition
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results
            minimum_start_date: Minimum start date to filter milestones. Format: RFC3339 timestamp
            related_event_ticker: Filter by related event ticker
            type: Filter by milestone type
            limit: Number of milestones to return per page
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.milestones.list(limit=123)
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "limit",
            to_encodable(item=limit, dump_with=int),
            style="form",
            explode=True,
        )
        if not isinstance(category, type_utils.NotGiven):
            encode_query_param(
                _query,
                "category",
                to_encodable(item=category, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(competition, type_utils.NotGiven):
            encode_query_param(
                _query,
                "competition",
                to_encodable(item=competition, dump_with=str),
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
        if not isinstance(minimum_start_date, type_utils.NotGiven):
            encode_query_param(
                _query,
                "minimum_start_date",
                to_encodable(item=minimum_start_date, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(related_event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "related_event_ticker",
                to_encodable(item=related_event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(type_, type_utils.NotGiven):
            encode_query_param(
                _query,
                "type",
                to_encodable(item=type_, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/milestones",
            query_params=_query,
            cast_to=models.MilestonesListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        milestone_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MilestonesGetResponse:
        """
        Get Milestone

         Endpoint for getting data about a specific milestone by its ID.

        GET /milestones/{milestone_id}

        Args:
            milestone_id: Milestone ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.milestones.get(milestone_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/milestones/{milestone_id}",
            cast_to=models.MilestonesGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncMilestonesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        limit: int,
        category: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        competition: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        minimum_start_date: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        related_event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MilestonesListResponse:
        """
        Get Milestones

         Endpoint for getting data about milestones with optional filtering.

        GET /milestones

        Args:
            category: Filter by milestone category
            competition: Filter by competition
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results
            minimum_start_date: Minimum start date to filter milestones. Format: RFC3339 timestamp
            related_event_ticker: Filter by related event ticker
            type: Filter by milestone type
            limit: Number of milestones to return per page
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.milestones.list(limit=123)
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "limit",
            to_encodable(item=limit, dump_with=int),
            style="form",
            explode=True,
        )
        if not isinstance(category, type_utils.NotGiven):
            encode_query_param(
                _query,
                "category",
                to_encodable(item=category, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(competition, type_utils.NotGiven):
            encode_query_param(
                _query,
                "competition",
                to_encodable(item=competition, dump_with=str),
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
        if not isinstance(minimum_start_date, type_utils.NotGiven):
            encode_query_param(
                _query,
                "minimum_start_date",
                to_encodable(item=minimum_start_date, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(related_event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "related_event_ticker",
                to_encodable(item=related_event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(type_, type_utils.NotGiven):
            encode_query_param(
                _query,
                "type",
                to_encodable(item=type_, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/milestones",
            query_params=_query,
            cast_to=models.MilestonesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        milestone_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MilestonesGetResponse:
        """
        Get Milestone

         Endpoint for getting data about a specific milestone by its ID.

        GET /milestones/{milestone_id}

        Args:
            milestone_id: Milestone ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.milestones.get(milestone_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/milestones/{milestone_id}",
            cast_to=models.MilestonesGetResponse,
            request_options=request_options or default_request_options(),
        )
