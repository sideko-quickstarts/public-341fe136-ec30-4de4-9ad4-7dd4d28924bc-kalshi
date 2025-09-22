import typing

from kalshi_py.resources.api_keys.generate import AsyncGenerateClient, GenerateClient
from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class ApiKeysClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.generate = GenerateClient(base_client=self._base_client)

    def delete(
        self, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete API Key

         Endpoint for deleting an existing API key.  This endpoint permanently deletes an API key. Once deleted, the key can no longer be used for authentication. This action cannot be undone.

        DELETE /api_keys/{api_key}

        Args:
            api_key: API key ID to delete
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content - API key successfully deleted

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.api_keys.delete(api_key="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/api_keys/{api_key}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ApiKeysListResponse:
        """
        Get API Keys

         Endpoint for retrieving all API keys associated with the authenticated user.  API keys allow programmatic access to the platform without requiring username/password authentication. Each key has a unique identifier and name.

        GET /api_keys

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.api_keys.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/api_keys",
            cast_to=models.ApiKeysListResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        public_key: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.ApiKeysCreateResponse:
        """
        Create API Key

         Endpoint for creating a new API key with a user-provided public key.  This endpoint allows users with Premier or Market Maker API usage levels to create API keys by providing their own RSA public key. The platform will use this public key to verify signatures on API requests.

        POST /api_keys

        Args:
            name: Name for the API key. This helps identify the key's purpose.
            public_key: RSA public key in PEM format. This will be used to verify signatures on API requests.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.api_keys.create()
        ```
        """
        _json = to_encodable(
            item={"name": name, "public_key": public_key},
            dump_with=params._SerializerApiKeysCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/api_keys",
            json=_json,
            cast_to=models.ApiKeysCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncApiKeysClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.generate = AsyncGenerateClient(base_client=self._base_client)

    async def delete(
        self, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete API Key

         Endpoint for deleting an existing API key.  This endpoint permanently deletes an API key. Once deleted, the key can no longer be used for authentication. This action cannot be undone.

        DELETE /api_keys/{api_key}

        Args:
            api_key: API key ID to delete
            request_options: Additional options to customize the HTTP request

        Returns:
            No Content - API key successfully deleted

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.api_keys.delete(api_key="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/api_keys/{api_key}",
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ApiKeysListResponse:
        """
        Get API Keys

         Endpoint for retrieving all API keys associated with the authenticated user.  API keys allow programmatic access to the platform without requiring username/password authentication. Each key has a unique identifier and name.

        GET /api_keys

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.api_keys.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/api_keys",
            cast_to=models.ApiKeysListResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        public_key: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.ApiKeysCreateResponse:
        """
        Create API Key

         Endpoint for creating a new API key with a user-provided public key.  This endpoint allows users with Premier or Market Maker API usage levels to create API keys by providing their own RSA public key. The platform will use this public key to verify signatures on API requests.

        POST /api_keys

        Args:
            name: Name for the API key. This helps identify the key's purpose.
            public_key: RSA public key in PEM format. This will be used to verify signatures on API requests.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.api_keys.create()
        ```
        """
        _json = to_encodable(
            item={"name": name, "public_key": public_key},
            dump_with=params._SerializerApiKeysCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/api_keys",
            json=_json,
            cast_to=models.ApiKeysCreateResponse,
            request_options=request_options or default_request_options(),
        )
