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


class IncentiveProgramsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.IncentiveProgramsListResponse:
        """
        Get Volume Incentives

         List volume incentives with optional filters. Volume incentives are rewards programs for trading activity on specific markets.

        GET /incentive_programs

        Args:
            limit: Number of results per page. Defaults to 100. Maximum value is 10000.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.incentive_programs.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/incentive_programs",
            query_params=_query,
            cast_to=models.IncentiveProgramsListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncIncentiveProgramsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.IncentiveProgramsListResponse:
        """
        Get Volume Incentives

         List volume incentives with optional filters. Volume incentives are rewards programs for trading activity on specific markets.

        GET /incentive_programs

        Args:
            limit: Number of results per page. Defaults to 100. Maximum value is 10000.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.incentive_programs.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/incentive_programs",
            query_params=_query,
            cast_to=models.IncentiveProgramsListResponse,
            request_options=request_options or default_request_options(),
        )
