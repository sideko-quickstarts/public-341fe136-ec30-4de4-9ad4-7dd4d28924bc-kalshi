import pydantic
import typing

from .communications_rfqs_list_response_rfqs_item import (
    CommunicationsRfqsListResponseRfqsItem,
)


class CommunicationsRfqsListResponse(pydantic.BaseModel):
    """
    CommunicationsRfqsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    Cursor for pagination to get the next page of results.
    """
    rfqs: typing.Optional[typing.List[CommunicationsRfqsListResponseRfqsItem]] = (
        pydantic.Field(alias="rfqs", default=None)
    )
    """
    List of RFQs matching the query criteria.
    """
