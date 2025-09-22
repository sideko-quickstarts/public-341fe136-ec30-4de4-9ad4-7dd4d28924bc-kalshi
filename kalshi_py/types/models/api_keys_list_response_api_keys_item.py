import pydantic
import typing


class ApiKeysListResponseApiKeysItem(pydantic.BaseModel):
    """
    ApiKeysListResponseApiKeysItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_key_id: typing.Optional[str] = pydantic.Field(alias="api_key_id", default=None)
    """
    Unique identifier for the API key.
    """
    created_ts: typing.Optional[str] = pydantic.Field(alias="created_ts", default=None)
    """
    Timestamp when the API key was created.
    """
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    """
    User-provided name for the API key.
    """
