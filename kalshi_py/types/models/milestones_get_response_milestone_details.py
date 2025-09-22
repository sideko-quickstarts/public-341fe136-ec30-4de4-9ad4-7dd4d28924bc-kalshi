import pydantic
import typing


class MilestonesGetResponseMilestoneDetails(pydantic.BaseModel):
    """
    MilestonesGetResponseMilestoneDetails
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    key: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(
        alias="key", default=None
    )
    """
    Generic object type
    """
