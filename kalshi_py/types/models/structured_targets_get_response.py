import pydantic
import typing

from .structured_targets_get_response_structured_target import (
    StructuredTargetsGetResponseStructuredTarget,
)


class StructuredTargetsGetResponse(pydantic.BaseModel):
    """
    StructuredTargetsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    structured_target: typing.Optional[StructuredTargetsGetResponseStructuredTarget] = (
        pydantic.Field(alias="structured_target", default=None)
    )
