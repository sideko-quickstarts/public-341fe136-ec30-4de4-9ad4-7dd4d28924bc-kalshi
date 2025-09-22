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


class StructuredTargetsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        competition: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        page_size: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.StructuredTargetsListResponse:
        """
        Get Structured Targets

         Endpoint for getting data about structured targets.

        GET /structured_targets

        Args:
            competition: Competition filter
            cursor: Pagination cursor
            page_size: Page size (min: 1, max: 2000)
            type: Type of structured target
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.structured_targets.list()
        ```
        """
        _query: QueryParams = {}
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
        if not isinstance(page_size, type_utils.NotGiven):
            encode_query_param(
                _query,
                "page_size",
                to_encodable(item=page_size, dump_with=int),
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
            path="/structured_targets",
            query_params=_query,
            cast_to=models.StructuredTargetsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        structured_target_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.StructuredTargetsGetResponse:
        """
        Get Structured Target

         Endpoint for getting data about a specific structured target by its ID.

        GET /structured_targets/{structured_target_id}

        Args:
            structured_target_id: Structured Target ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.structured_targets.get(structured_target_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/structured_targets/{structured_target_id}",
            cast_to=models.StructuredTargetsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncStructuredTargetsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        competition: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        page_size: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.StructuredTargetsListResponse:
        """
        Get Structured Targets

         Endpoint for getting data about structured targets.

        GET /structured_targets

        Args:
            competition: Competition filter
            cursor: Pagination cursor
            page_size: Page size (min: 1, max: 2000)
            type: Type of structured target
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.structured_targets.list()
        ```
        """
        _query: QueryParams = {}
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
        if not isinstance(page_size, type_utils.NotGiven):
            encode_query_param(
                _query,
                "page_size",
                to_encodable(item=page_size, dump_with=int),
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
            path="/structured_targets",
            query_params=_query,
            cast_to=models.StructuredTargetsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        structured_target_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.StructuredTargetsGetResponse:
        """
        Get Structured Target

         Endpoint for getting data about a specific structured target by its ID.

        GET /structured_targets/{structured_target_id}

        Args:
            structured_target_id: Structured Target ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.structured_targets.get(structured_target_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/structured_targets/{structured_target_id}",
            cast_to=models.StructuredTargetsGetResponse,
            request_options=request_options or default_request_options(),
        )
