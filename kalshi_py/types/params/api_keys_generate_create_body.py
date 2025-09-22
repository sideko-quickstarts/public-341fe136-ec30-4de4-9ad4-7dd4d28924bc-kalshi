import pydantic
import typing
import typing_extensions


class ApiKeysGenerateCreateBody(typing_extensions.TypedDict):
    """
    ApiKeysGenerateCreateBody
    """

    name: typing_extensions.NotRequired[str]
    """
    Name for the API key. This helps identify the key's purpose.
    """


class _SerializerApiKeysGenerateCreateBody(pydantic.BaseModel):
    """
    Serializer for ApiKeysGenerateCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
