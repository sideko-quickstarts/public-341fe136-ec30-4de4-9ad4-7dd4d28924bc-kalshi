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


class GenerateClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.ApiKeysGenerateCreateResponse:
        """
        Generate API Key

         Endpoint for generating a new API key with an automatically created key pair.  This endpoint generates both a public and private RSA key pair. The public key is stored on the platform, while the private key is returned to the user and must be stored securely. The private key cannot be retrieved again.

        POST /api_keys/generate

        Args:
            name: Name for the API key. This helps identify the key's purpose.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.api_keys.generate.create()
        ```
        """
        _json = to_encodable(
            item={"name": name}, dump_with=params._SerializerApiKeysGenerateCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/api_keys/generate",
            json=_json,
            cast_to=models.ApiKeysGenerateCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncGenerateClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.ApiKeysGenerateCreateResponse:
        """
        Generate API Key

         Endpoint for generating a new API key with an automatically created key pair.  This endpoint generates both a public and private RSA key pair. The public key is stored on the platform, while the private key is returned to the user and must be stored securely. The private key cannot be retrieved again.

        POST /api_keys/generate

        Args:
            name: Name for the API key. This helps identify the key's purpose.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.api_keys.generate.create()
        ```
        """
        _json = to_encodable(
            item={"name": name}, dump_with=params._SerializerApiKeysGenerateCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/api_keys/generate",
            json=_json,
            cast_to=models.ApiKeysGenerateCreateResponse,
            request_options=request_options or default_request_options(),
        )
