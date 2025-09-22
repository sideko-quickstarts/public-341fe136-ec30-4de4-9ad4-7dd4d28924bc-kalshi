import pydantic
import typing

from .milestones_list_response_milestones_item import (
    MilestonesListResponseMilestonesItem,
)


class MilestonesListResponse(pydantic.BaseModel):
    """
    MilestonesListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    Cursor for pagination.
    """
    milestones: typing.Optional[typing.List[MilestonesListResponseMilestonesItem]] = (
        pydantic.Field(alias="milestones", default=None)
    )
    """
    List of milestones.
    """
