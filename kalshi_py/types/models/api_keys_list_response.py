import pydantic
import typing

from .api_keys_list_response_api_keys_item import ApiKeysListResponseApiKeysItem


class ApiKeysListResponse(pydantic.BaseModel):
    """
    ApiKeysListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_keys: typing.Optional[typing.List[ApiKeysListResponseApiKeysItem]] = (
        pydantic.Field(alias="api_keys", default=None)
    )
    """
    List of all API keys associated with the user.
    """
