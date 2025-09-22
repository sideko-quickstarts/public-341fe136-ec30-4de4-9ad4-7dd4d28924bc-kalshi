import pydantic
import typing

from .multivariate_event_collections_get_response_multivariate_contract import (
    MultivariateEventCollectionsGetResponseMultivariateContract,
)


class MultivariateEventCollectionsGetResponse(pydantic.BaseModel):
    """
    MultivariateEventCollectionsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    multivariate_contract: typing.Optional[
        MultivariateEventCollectionsGetResponseMultivariateContract
    ] = pydantic.Field(alias="multivariate_contract", default=None)
