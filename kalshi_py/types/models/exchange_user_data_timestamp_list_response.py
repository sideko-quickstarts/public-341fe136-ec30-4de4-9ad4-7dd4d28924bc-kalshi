import pydantic
import typing


class ExchangeUserDataTimestampListResponse(pydantic.BaseModel):
    """
    ExchangeUserDataTimestampListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    as_of_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="as_of_time", default=None
    )
