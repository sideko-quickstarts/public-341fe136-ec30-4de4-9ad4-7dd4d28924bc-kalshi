import pydantic
import typing

from .milestones_get_response_milestone import MilestonesGetResponseMilestone


class MilestonesGetResponse(pydantic.BaseModel):
    """
    MilestonesGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    milestone: typing.Optional[MilestonesGetResponseMilestone] = pydantic.Field(
        alias="milestone", default=None
    )
