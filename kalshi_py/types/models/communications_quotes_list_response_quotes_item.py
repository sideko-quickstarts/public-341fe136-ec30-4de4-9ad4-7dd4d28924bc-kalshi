import pydantic
import typing


class CommunicationsQuotesListResponseQuotesItem(pydantic.BaseModel):
    """
    CommunicationsQuotesListResponseQuotesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    accepted_side: typing.Optional[str] = pydantic.Field(
        alias="accepted_side", default=None
    )
    """
    The side that was accepted (yes or no).
    """
    accepted_ts: typing.Optional[str] = pydantic.Field(
        alias="accepted_ts", default=None
    )
    """
    Timestamp when the quote was accepted.
    """
    cancellation_reason: typing.Optional[str] = pydantic.Field(
        alias="cancellation_reason", default=None
    )
    """
    Reason for quote cancellation if cancelled.
    """
    cancelled_ts: typing.Optional[str] = pydantic.Field(
        alias="cancelled_ts", default=None
    )
    """
    Timestamp when the quote was cancelled.
    """
    confirmed_ts: typing.Optional[str] = pydantic.Field(
        alias="confirmed_ts", default=None
    )
    """
    Timestamp when the quote was confirmed.
    """
    contracts: typing.Optional[int] = pydantic.Field(alias="contracts", default=None)
    """
    Number of contracts in the quote.
    """
    created_ts: typing.Optional[str] = pydantic.Field(alias="created_ts", default=None)
    """
    Timestamp when the quote was created.
    """
    creator_id: typing.Optional[str] = pydantic.Field(alias="creator_id", default=None)
    creator_order_id: typing.Optional[str] = pydantic.Field(
        alias="creator_order_id", default=None
    )
    creator_user_id: typing.Optional[str] = pydantic.Field(
        alias="creator_user_id", default=None
    )
    executed_ts: typing.Optional[str] = pydantic.Field(
        alias="executed_ts", default=None
    )
    """
    Timestamp when the quote was executed.
    """
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    """
    The ticker of the market this quote is for.
    """
    no_bid: typing.Optional[int] = pydantic.Field(alias="no_bid", default=None)
    no_contracts_offered: typing.Optional[int] = pydantic.Field(
        alias="no_contracts_offered", default=None
    )
    """
    Number of NO contracts offered in the quote.
    """
    rest_remainder: typing.Optional[bool] = pydantic.Field(
        alias="rest_remainder", default=None
    )
    """
    Whether to rest the remainder of the quote after execution.
    """
    rfq_creator_id: typing.Optional[str] = pydantic.Field(
        alias="rfq_creator_id", default=None
    )
    rfq_creator_order_id: typing.Optional[str] = pydantic.Field(
        alias="rfq_creator_order_id", default=None
    )
    rfq_creator_user_id: typing.Optional[str] = pydantic.Field(
        alias="rfq_creator_user_id", default=None
    )
    rfq_id: typing.Optional[str] = pydantic.Field(alias="rfq_id", default=None)
    rfq_target_cost_centi_cents: typing.Optional[int] = pydantic.Field(
        alias="rfq_target_cost_centi_cents", default=None
    )
    status: typing.Optional[str] = pydantic.Field(alias="status", default=None)
    updated_ts: typing.Optional[str] = pydantic.Field(alias="updated_ts", default=None)
    """
    Timestamp when the quote was last updated.
    """
    yes_bid: typing.Optional[int] = pydantic.Field(alias="yes_bid", default=None)
    yes_contracts_offered: typing.Optional[int] = pydantic.Field(
        alias="yes_contracts_offered", default=None
    )
    """
    Number of YES contracts offered in the quote.
    """
