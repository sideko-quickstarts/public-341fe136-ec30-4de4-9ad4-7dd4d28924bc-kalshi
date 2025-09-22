import pydantic
import typing


class CommunicationsIdListResponse(pydantic.BaseModel):
    """
    CommunicationsIdListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    communications_id: typing.Optional[str] = pydantic.Field(
        alias="communications_id", default=None
    )
