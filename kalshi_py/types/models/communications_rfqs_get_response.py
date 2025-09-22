import pydantic
import typing

from .communications_rfqs_get_response_rfq import CommunicationsRfqsGetResponseRfq


class CommunicationsRfqsGetResponse(pydantic.BaseModel):
    """
    CommunicationsRfqsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    rfq: typing.Optional[CommunicationsRfqsGetResponseRfq] = pydantic.Field(
        alias="rfq", default=None
    )
