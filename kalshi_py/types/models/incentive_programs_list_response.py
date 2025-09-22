import pydantic
import typing

from .incentive_programs_list_response_incentive_programs_item import (
    IncentiveProgramsListResponseIncentiveProgramsItem,
)


class IncentiveProgramsListResponse(pydantic.BaseModel):
    """
    IncentiveProgramsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    incentive_programs: typing.Optional[
        typing.List[IncentiveProgramsListResponseIncentiveProgramsItem]
    ] = pydantic.Field(alias="incentive_programs", default=None)
    next_cursor: typing.Optional[str] = pydantic.Field(
        alias="next_cursor", default=None
    )
