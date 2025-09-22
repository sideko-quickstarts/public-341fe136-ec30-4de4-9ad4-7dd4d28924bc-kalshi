import pydantic
import typing

from .multivariate_event_collections_list_response_multivariate_contracts_item import (
    MultivariateEventCollectionsListResponseMultivariateContractsItem,
)


class MultivariateEventCollectionsListResponse(pydantic.BaseModel):
    """
    MultivariateEventCollectionsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    The Cursor represents a pointer to the next page of records in the pagination. Use the value returned here in the cursor query parameter for this end-point to get the next page containing limit records. An empty value of this field indicates there is no next page.
    """
    multivariate_contracts: typing.Optional[
        typing.List[MultivariateEventCollectionsListResponseMultivariateContractsItem]
    ] = pydantic.Field(alias="multivariate_contracts", default=None)
    """
    List of multivariate event collections.
    """
