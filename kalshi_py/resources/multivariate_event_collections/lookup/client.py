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


class LookupClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        collection_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsLookupListResponse:
        """
        Get Multivariate Event Collection Lookup History

         Endpoint for retrieving which markets in an event collection were recently looked up.

        GET /multivariate_event_collections/{collection_ticker}/lookup

        Args:
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.multivariate_event_collections.lookup.list(collection_ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/multivariate_event_collections/{collection_ticker}/lookup",
            cast_to=models.MultivariateEventCollectionsLookupListResponse,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        collection_ticker: str,
        selected_markets: typing.Union[
            typing.Optional[
                typing.List[
                    params.MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsLookupUpdateResponse:
        """
        Lookup Tickers For Market In Multivariate Event Collection

         Endpoint for looking up an individual market in a multivariate event collection. If CreateMarketInMultivariateEventCollection has never been hit with that variable combination before, this will return a 404.

        PUT /multivariate_event_collections/{collection_ticker}/lookup

        Args:
            selected_markets: List of selected markets that act as parameters to determine which market is produced.
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.multivariate_event_collections.lookup.update(collection_ticker="string")
        ```
        """
        _json = to_encodable(
            item={"selected_markets": selected_markets},
            dump_with=params._SerializerMultivariateEventCollectionsLookupUpdateBody,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/multivariate_event_collections/{collection_ticker}/lookup",
            json=_json,
            cast_to=models.MultivariateEventCollectionsLookupUpdateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncLookupClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        collection_ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsLookupListResponse:
        """
        Get Multivariate Event Collection Lookup History

         Endpoint for retrieving which markets in an event collection were recently looked up.

        GET /multivariate_event_collections/{collection_ticker}/lookup

        Args:
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.multivariate_event_collections.lookup.list(
            collection_ticker="string"
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/multivariate_event_collections/{collection_ticker}/lookup",
            cast_to=models.MultivariateEventCollectionsLookupListResponse,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        collection_ticker: str,
        selected_markets: typing.Union[
            typing.Optional[
                typing.List[
                    params.MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MultivariateEventCollectionsLookupUpdateResponse:
        """
        Lookup Tickers For Market In Multivariate Event Collection

         Endpoint for looking up an individual market in a multivariate event collection. If CreateMarketInMultivariateEventCollection has never been hit with that variable combination before, this will return a 404.

        PUT /multivariate_event_collections/{collection_ticker}/lookup

        Args:
            selected_markets: List of selected markets that act as parameters to determine which market is produced.
            collection_ticker: Collection ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.multivariate_event_collections.lookup.update(
            collection_ticker="string"
        )
        ```
        """
        _json = to_encodable(
            item={"selected_markets": selected_markets},
            dump_with=params._SerializerMultivariateEventCollectionsLookupUpdateBody,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/multivariate_event_collections/{collection_ticker}/lookup",
            json=_json,
            cast_to=models.MultivariateEventCollectionsLookupUpdateResponse,
            request_options=request_options or default_request_options(),
        )
