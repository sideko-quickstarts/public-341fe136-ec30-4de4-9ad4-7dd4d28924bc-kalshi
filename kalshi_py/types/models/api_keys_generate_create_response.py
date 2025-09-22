import pydantic
import typing


class ApiKeysGenerateCreateResponse(pydantic.BaseModel):
    """
    ApiKeysGenerateCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_key_id: typing.Optional[str] = pydantic.Field(alias="api_key_id", default=None)
    """
    Unique identifier for the newly generated API key.
    """
    private_key: typing.Optional[str] = pydantic.Field(
        alias="private_key", default=None
    )
    """
    RSA private key in PEM format. This must be stored securely and cannot be retrieved again after this response.
    """
