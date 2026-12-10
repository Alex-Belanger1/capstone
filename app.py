"""Streamlit view adapted from Project 2's mandate-screen layout."""

import streamlit as st

from screen import historical_valuation, screen_position


st.set_page_config(page_title="FIGR Committee Screen", layout="wide")
st.title("FIGR Committee Screen")
st.caption("Historical replay for education. The development baseline uses Codex-assisted code.")
replay = st.sidebar.radio("Decision date", ["October 16 · Project 1", "November 16 · post-Q3"])
if replay.startswith("November"):
    from q3_view import render_q3

    render_q3()
    st.stop()

try:
    valuation = historical_valuation()
    screen = screen_position(valuation)
except ValueError as error:
    st.error(str(error))
    st.stop()

st.write(f"{valuation.as_of:%B %d, %Y} regular-session close · {valuation.issuer} · USD per share")
st.subheader(screen.replay_action)
st.write("Original Project 1 valuation. Use the November decision date for the five-year exit model and AI evidence review.")

st.header("Corporate valuation")
price, downside, base, upside = st.columns(4)
price.metric("Observed close", f"${valuation.price_usd:.2f}")
downside.metric("Downside value", f"${valuation.downside_usd:.2f}")
base.metric("Base value", f"${valuation.base_usd:.2f}")
upside.metric("Upside value", f"${valuation.upside_usd:.2f}")
st.caption("DCF scenario estimates use the Project 1 mechanical lender bridge and Q2 2026 financials.")

st.header("Portfolio limits")
market_cap, issuer_cap, loss, maximum = st.columns(4)
market_cap.metric("Equity market cap", f"${screen.market_cap_millions / 1000:.2f}B")
issuer_cap.metric("Single-issuer cap", f"{screen.issuer_weight_cap:.2%}")
loss.metric("Downside loss at issuer cap", f"{screen.downside_at_issuer_cap:.2%}")
maximum.metric("Maximum usable weight", f"{screen.usable_weight:.2%}")
st.caption(f"Calculated cap: {screen.maximum_weight:.6%}. Usable weights round down in 0.01-percentage-point increments.")
st.caption(
    f"Approximate equity market cap uses {valuation.basic_shares_millions:.3f} million basic "
    f"shares as of {valuation.share_count_as_of:%B %d, %Y}. The downside loss assumes the "
    "rest of the portfolio is flat. The maximum weight is a sizing limit."
)

st.header("Entry checks")
st.write(
    f"10% margin of safety {'passes' if screen.margin_passes else 'fails'}. "
    f"Price must be at or below ${screen.maximum_entry_price_by_valuation:.2f}."
)
st.write("The later post-Q3 model evaluates the five-year return hurdle using information available on November 16.")
