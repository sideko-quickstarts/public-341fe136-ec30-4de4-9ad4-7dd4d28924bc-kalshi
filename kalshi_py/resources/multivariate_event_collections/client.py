import typing

from kalshi_py.resources.multivariate_event_collections.lookup import (
    AsyncLookupClient,
    LookupClient,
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


class MultivariateEventCollectionsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.lookup = LookupClient(base_client=self._base_client)

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.MultivariateEventCollectionsListResponse:
        """
        Get Multivariate Event Collections

         Endpoint for getting data about multivariate event collections.

        GET /multivariate_event_collections

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.multivariate_event_collections.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/multivariate_event_collections",
            cast_to=models.MultivariateEventCollectionsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        collection_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsGetResponse:
        """
        Get Multivariate Event Collection

         Endpoint for getting data about a multivariate event collection by its ticker.

        GET /multivariate_event_collections/{collection_ticker}

        Args:
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.multivariate_event_collections.get(collection_ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/multivariate_event_collections/{collection_ticker}",
            cast_to=models.MultivariateEventCollectionsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        collection_ticker: str,
        selected_markets: typing.Union[
            typing.Optional[
                typing.List[
                    params.MultivariateEventCollectionsCreateBodySelectedMarketsItem
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsCreateResponse:
        """
        Create Market In Multivariate Event Collection

         Endpoint for looking up an individual market in a multivariate event collection. This endpoint must be hit at least once before trading or looking up a market.

        POST /multivariate_event_collections/{collection_ticker}

        Args:
            selected_markets: List of selected markets that act as parameters to determine which market is created.
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.multivariate_event_collections.create(collection_ticker="string")
        ```
        """
        _json = to_encodable(
            item={"selected_markets": selected_markets},
            dump_with=params._SerializerMultivariateEventCollectionsCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/multivariate_event_collections/{collection_ticker}",
            json=_json,
            cast_to=models.MultivariateEventCollectionsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncMultivariateEventCollectionsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.lookup = AsyncLookupClient(base_client=self._base_client)

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.MultivariateEventCollectionsListResponse:
        """
        Get Multivariate Event Collections

         Endpoint for getting data about multivariate event collections.

        GET /multivariate_event_collections

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.multivariate_event_collections.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/multivariate_event_collections",
            cast_to=models.MultivariateEventCollectionsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        collection_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsGetResponse:
        """
        Get Multivariate Event Collection

         Endpoint for getting data about a multivariate event collection by its ticker.

        GET /multivariate_event_collections/{collection_ticker}

        Args:
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.multivariate_event_collections.get(collection_ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/multivariate_event_collections/{collection_ticker}",
            cast_to=models.MultivariateEventCollectionsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        collection_ticker: str,
        selected_markets: typing.Union[
            typing.Optional[
                typing.List[
                    params.MultivariateEventCollectionsCreateBodySelectedMarketsItem
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsCreateResponse:
        """
        Create Market In Multivariate Event Collection

         Endpoint for looking up an individual market in a multivariate event collection. This endpoint must be hit at least once before trading or looking up a market.

        POST /multivariate_event_collections/{collection_ticker}

        Args:
            selected_markets: List of selected markets that act as parameters to determine which market is created.
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.multivariate_event_collections.create(collection_ticker="string")
        ```
        """
        _json = to_encodable(
            item={"selected_markets": selected_markets},
            dump_with=params._SerializerMultivariateEventCollectionsCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/multivariate_event_collections/{collection_ticker}",
            json=_json,
            cast_to=models.MultivariateEventCollectionsCreateResponse,
            request_options=request_options or default_request_options(),
        )
