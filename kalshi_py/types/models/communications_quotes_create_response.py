import pydantic
import typing


class CommunicationsQuotesCreateResponse(pydantic.BaseModel):
    """
    CommunicationsQuotesCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    """
    The ID of the newly created quote.
    """
