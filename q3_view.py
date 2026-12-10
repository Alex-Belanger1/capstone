"""Post-filing research and committee screens."""

import pandas as pd
import streamlit as st

from exit_valuation import render_exit_valuation
from growth_forecast import build_forecast, growth_diagnostics, q4_anchor
from purdue_evidence import load_recorded_review, render as render_purdue_review
from q3_evidence import show_evidence


def render_q3():
    st.write("November 16, 2026 close · FIGR · post-Q3 filing")
    section = st.radio("Committee exhibit", ["Earnings", "Five-year model", "AI evidence"], horizontal=True)
    if section == "Earnings":
        show_evidence()
        return
    recorded_review = load_recorded_review()
    if section == "AI evidence":
        supported = render_purdue_review(recorded_review)
        st.session_state["q3_claim_reviewed"] = supported
        st.write("Product claim eligible for use with the recorded qualifications." if supported
                 else "Committee use of the product-profitability claim is deferred.")
        return

    st.header("Five-year volume and exit valuation")
    maturity = st.select_slider("Year-five volume growth (%)", [5.0, 7.5, 10.0], value=7.5)
    weight = st.slider("Weight on observed HELOC log growth (%)", 0, 100, 50, 5)
    connect_percent = st.number_input("HELOC Connect gross take rate (%)", min_value=2.90,
                                      max_value=3.40, value=3.15, step=0.05, format="%.2f")
    # Match the input's hundredth-of-a-percent precision before checking bounds.
    connect_rate = round(connect_percent / 100, 4)
    rows = build_forecast(maturity / 100, weight / 100, connect_gross_take=connect_rate)
    with st.expander("Starting volumes, fitted trends and forecast error"):
        st.write("Quarterly product volume at Q4 guidance midpoint ($ billions, estimated)", q4_anchor())
        st.dataframe(growth_diagnostics(), hide_index=True)
        st.write("Fit log(volume) against quarter for each HELOC line. The annualized historical log slope gets the selected weight. The remaining weight goes to the mature log growth rate. Annual growth then fades with ln(year)/ln(5). The acquired product lines start at the selected maturity rate because their post-deal history covers one month.")
        st.caption("One held-out quarter tests short-term extrapolation. Trend persistence and five-year maturity are analyst assumptions. The initial annual run rate uses four times the Q4 guidance midpoint.")
    summary = pd.DataFrame([{
        "Year": row["year"], "Volume ($B)": row["volume_bn"],
        "Volume growth (%)": row["growth"] * 100, "Blended gross take (%)": row["gross_take_rate"] * 100,
        "Gross take dollars ($B)": row["gross_take_bn"],
    } for row in rows])
    st.dataframe(summary, hide_index=True)
    volume_frame = pd.DataFrame([{name: values["volume_bn"] for name, values in row["products"].items()}
                                 for row in rows], index=summary["Year"])
    st.line_chart(volume_frame, x_label="Forecast year", y_label="Annual product volume ($ billions)")
    with st.expander("Volume and gross take by product"):
        st.dataframe([{
            "Year": row["year"], "Product": name, "Volume ($B)": product["volume_bn"],
            "Growth (%)": 100 * product["growth"], "Gross take (%)": 100 * product["gross_take_rate"],
            "Gross take ($M)": 1000 * product["gross_take_bn"],
        } for row in rows for name, product in row["products"].items()], hide_index=True)
        st.write("Gross take rates start at management's near-term range midpoints. The HELOC Connect control applies the selected rate in each forecast year, including the downside scenario used for sizing.")
    render_exit_valuation(rows, connect_gross_take=connect_rate)
    if recorded_review is not None:
        st.success(f"Product evidence review: {recorded_review['analyst_disposition']}. Open AI evidence for the recorded reasoning.")
    elif st.session_state.get("q3_claim_reviewed", False):
        st.success("Product evidence review completed in this session.")
    else:
        st.warning("Product evidence review is pending.")
    st.info("System recommendation: defer approval for allocation decisions pending independent support for growth, cash conversion and the exit premium.")
