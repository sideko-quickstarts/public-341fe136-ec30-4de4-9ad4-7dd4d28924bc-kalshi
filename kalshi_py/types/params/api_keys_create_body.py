import pydantic
import typing
import typing_extensions


class ApiKeysCreateBody(typing_extensions.TypedDict):
    """
    ApiKeysCreateBody
    """

    name: typing_extensions.NotRequired[str]
    """
    Name for the API key. This helps identify the key's purpose.
    """

    public_key: typing_extensions.NotRequired[str]
    """
    RSA public key in PEM format. This will be used to verify signatures on API requests.
    """


class _SerializerApiKeysCreateBody(pydantic.BaseModel):
    """
    Serializer for ApiKeysCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    public_key: typing.Optional[str] = pydantic.Field(alias="public_key", default=None)
