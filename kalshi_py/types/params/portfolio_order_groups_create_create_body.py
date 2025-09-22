import pydantic
import typing
import typing_extensions


class PortfolioOrderGroupsCreateCreateBody(typing_extensions.TypedDict):
    """
    PortfolioOrderGroupsCreateCreateBody
    """

    contracts_limit: typing_extensions.NotRequired[int]
    """
    Specifies the maximum number of contracts that can be matched within this group.
    """


class _SerializerPortfolioOrderGroupsCreateCreateBody(pydantic.BaseModel):
    """
    Serializer for PortfolioOrderGroupsCreateCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    contracts_limit: typing.Optional[int] = pydantic.Field(
        alias="contracts_limit", default=None
    )
