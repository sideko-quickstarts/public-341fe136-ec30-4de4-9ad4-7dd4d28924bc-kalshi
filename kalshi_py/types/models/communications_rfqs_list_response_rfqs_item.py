import pydantic
import typing


class CommunicationsRfqsListResponseRfqsItem(pydantic.BaseModel):
    """
    CommunicationsRfqsListResponseRfqsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cancellation_reason: typing.Optional[str] = pydantic.Field(
        alias="cancellation_reason", default=None
    )
    """
    Reason for RFQ cancellation if cancelled.
    """
    cancelled_ts: typing.Optional[str] = pydantic.Field(
        alias="cancelled_ts", default=None
    )
    """
    Timestamp when the RFQ was cancelled.
    """
    contracts: typing.Optional[int] = pydantic.Field(alias="contracts", default=None)
    """
    Number of contracts requested in the RFQ.
    """
    created_ts: typing.Optional[str] = pydantic.Field(alias="created_ts", default=None)
    """
    Timestamp when the RFQ was created.
    """
    creator_id: typing.Optional[str] = pydantic.Field(alias="creator_id", default=None)
    creator_user_id: typing.Optional[str] = pydantic.Field(
        alias="creator_user_id", default=None
    )
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    """
    The ticker of the market this RFQ is for.
    """
    rest_remainder: typing.Optional[bool] = pydantic.Field(
        alias="rest_remainder", default=None
    )
    """
    Whether to rest the remainder of the RFQ after execution.
    """
    status: typing.Optional[str] = pydantic.Field(alias="status", default=None)
    target_cost_centi_cents: typing.Optional[int] = pydantic.Field(
        alias="target_cost_centi_cents", default=None
    )
    updated_ts: typing.Optional[str] = pydantic.Field(alias="updated_ts", default=None)
    """
    Timestamp when the RFQ was last updated.
    """
