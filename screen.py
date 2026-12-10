"""October 2026 FIGR valuation and position-sizing baseline."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal, ROUND_DOWN
from math import isfinite

from figr_integrated_model import BRIDGE, project, value_dcf


@dataclass(frozen=True)
class Valuation:
    issuer: str
    as_of: date
    price_usd: float
    basic_shares_millions: float
    share_count_as_of: date
    downside_usd: float
    base_usd: float
    upside_usd: float


def historical_valuation() -> Valuation:
    return Valuation(
        issuer="FIGR",
        as_of=date(2026, 10, 16),
        price_usd=27.13,
        basic_shares_millions=BRIDGE["basic_shares"],
        share_count_as_of=date(2026, 8, 7),
        downside_usd=value_dcf(project("downside"), "downside")["per_share"],
        base_usd=value_dcf(project("base"), "base")["per_share"],
        upside_usd=value_dcf(project("upside"), "upside")["per_share"],
    )


@dataclass(frozen=True)
class PortfolioScreen:
    market_cap_millions: float
    issuer_weight_cap: float
    maximum_weight: float
    downside_loss: float
    downside_at_issuer_cap: float
    maximum_entry_price_by_valuation: float
    margin_passes: bool
    replay_action: str

    @property
    def usable_weight(self) -> float:
        """Round the model cap down to a 0.01-percentage-point trade increment."""
        return float(Decimal(str(self.maximum_weight)).quantize(Decimal("0.0001"), rounding=ROUND_DOWN))


def screen_position(valuation: Valuation) -> PortfolioScreen:
    """Translate USD per share and millions of shares into portfolio weights."""
    inputs = (
        valuation.price_usd, valuation.basic_shares_millions,
        valuation.downside_usd, valuation.base_usd, valuation.upside_usd,
    )
    if (
        not all(isfinite(value) for value in inputs)
        or valuation.price_usd <= 0
        or valuation.basic_shares_millions <= 0
        or valuation.base_usd <= 0
        or not valuation.downside_usd <= valuation.base_usd <= valuation.upside_usd
        or valuation.share_count_as_of > valuation.as_of
    ):
        raise ValueError("Review the share count, dates, price and scenario values before sizing.")

    market_cap = valuation.price_usd * valuation.basic_shares_millions
    issuer_cap = 0.02 if market_cap <= 10_000 else 0.04
    downside_loss = 1 - min(valuation.price_usd, max(0, valuation.downside_usd)) / valuation.price_usd
    loss_cap = 0.01 / downside_loss if downside_loss > 0 else issuer_cap
    entry_ceiling = valuation.base_usd * 0.90
    margin_passes = valuation.price_usd <= entry_ceiling
    return PortfolioScreen(
        market_cap_millions=market_cap,
        issuer_weight_cap=issuer_cap,
        maximum_weight=min(issuer_cap, loss_cap),
        downside_loss=downside_loss,
        downside_at_issuer_cap=issuer_cap * downside_loss,
        maximum_entry_price_by_valuation=entry_ceiling,
        margin_passes=margin_passes,
        replay_action="Review required" if margin_passes else "Watch / do not initiate",
    )
