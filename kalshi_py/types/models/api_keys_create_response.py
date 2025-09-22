import pydantic
import typing


class ApiKeysCreateResponse(pydantic.BaseModel):
    """
    ApiKeysCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_key_id: typing.Optional[str] = pydantic.Field(alias="api_key_id", default=None)
    """
    Unique identifier for the newly created API key.
    """
