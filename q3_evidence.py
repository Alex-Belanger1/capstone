"""Reported Q3 evidence. Dollar amounts are in millions, except where labeled."""

import pandas as pd
import streamlit as st


FILING = "https://www.sec.gov/Archives/edgar/data/2064124/000162828026074112/figr-20260930.htm"
DECK = "https://investors.figure.com/static-files/0f18d691-6248-437d-bed0-67f1a5849ee5"
RELEASE = "https://investors.figure.com/news-releases/news-release-details/figure-technology-solutions-reports-third-quarter-2026-results"

# Quarterly flow measures except the two explicitly labeled nine-month comparisons.
DOLLARS = [
    ("Marketplace volume", 2469.446, 5796.309),
    ("Figure Connect volume", 1131.334, 4259.304),
    ("Figure-branded volume", 601.828, 810.326),
    ("Partner-branded volume (includes Connect)", 1867.618, 4985.983),
    ("GAAP net revenue", 156.365, 287.122),
    ("Figure-branded net revenue", 42.540, 53.583),
    ("Partner-branded net revenue", 77.184, 142.145),
    ("Ecosystem and technology fees", 35.691, 109.783),
    ("Origination fees", 21.415, 28.192),
    ("Loan sale gains, net", 62.618, 57.753),
    ("Servicing fees", 7.882, 18.358),
    ("GAAP net income", 89.822, 89.315),
    ("Adjusted EBITDA", 85.443, 163.564),
    ("Nine-month operating cash flow", 82.735, 105.653),
    ("Nine-month marketplace volume", 5672.576, 12957.483),
]
RATES = [
    ("Gross take rate", 5.2, 3.9),
    ("Net take rate", 4.4, 3.5),
    ("Net income / GAAP revenue", 57.4, 31.1),
    ("Adjusted EBITDA / adjusted net revenue", 55.1, 57.7),
]
PRODUCTS = [
    ("HELOC via Connect", 1.1, 3.7, 3.4, "2.9–3.4%"),
    ("HELOC outside Connect", 1.3, 1.4, 6.0, "5.0–6.0%"),
    ("Residential transition loans (RTL)", None, 0.6, 2.0, "1.5–2.0%"),
    ("Debt-service coverage ratio loans (DSCR)", None, 0.1, 3.9, "3.5–4.0%"),
]


def show_evidence():
    st.header("Earnings and product economics")
    st.write("September quarter, released November 12. The November 16 closing-price replay also incorporates the 10-Q filed that afternoon.")
    metrics = [{
        "Metric (USD millions)": name, "2025": prior, "2026": current,
        "YoY (%)": round(100 * (current / prior - 1), 1),
    } for name, prior, current in DOLLARS]
    st.dataframe(metrics, hide_index=True)
    st.caption("Quarterly figures unless labeled nine-month. Product, channel and fee rows overlap. Add Figure-branded and partner-branded volume to reconcile to the marketplace total.")
    st.table([{"Metric": name, "Q3 2025": f"{prior:.1f}%", "Q3 2026": f"{current:.1f}%",
               "Change (pp)": f"{current - prior:+.1f}"} for name, prior, current in RATES])
    st.line_chart(pd.DataFrame({
        "Gross take rate (%)": [5.2, 4.6, 4.5, 4.2, 3.9],
        "Net take rate (%)": [4.4, 3.9, 3.8, 3.6, 3.5],
    }, index=["2025 Q3", "2025 Q4", "2026 Q1", "2026 Q2", "2026 Q3"]))
    st.subheader("Gross take per dollar of product volume")
    st.table([{
        "Product": name, "Q3 2025 ($B)": prior, "Q3 2026 ($B)": current,
        "Volume YoY": f"{current / prior - 1:+.0%}" if prior else "Acquired Sep 2026",
        "Q3 gross take per $1": f"{rate:.1f}¢", "Near-term gross take": outlook,
    } for name, prior, current, rate, outlook in PRODUCTS])
    st.caption("Volumes on the product slide are rounded to $0.1B. Connect includes more than HELOCs. RTL had the lowest gross take per dollar. Figure reports a single segment, leaving actual product operating margins and cash conversion unobserved.")
    st.subheader("What did an incremental dollar of volume yield?")
    for name, revenue_change, volume_change in [
        ("Consolidated GAAP revenue", 287.122 - 156.365, 5796.309 - 2469.446),
        ("Figure-branded revenue", 53.583 - 42.540, 810.326 - 601.828),
        ("Partner-branded revenue", 142.145 - 77.184, 4985.983 - 1867.618),
        ("Consolidated operating cash flow (nine months)", 105.653 - 82.735, 12957.483 - 5672.576),
    ]:
        st.write(f"{name}: {100 * revenue_change / volume_change:.2f}¢ per additional $1 of volume, year over year.")
    st.caption("These ratios divide changes over matching periods. Acquisition effects, loan sales, purchases, working capital and fair-value changes limit their use as causal estimates of unit profitability.")
    with st.expander("Illustrative product cash conversion"):
        st.write("Set the share of each product's incremental gross take that survives acquisition costs, servicing, credit, funding, tax and reinvestment. The starting 25% for each product is an illustrative assumption. Product-level cash margins remain unverified.")
        cash_rows = []
        for name, _, _, rate, _ in PRODUCTS:
            conversion = st.number_input(f"{name} · cash conversion assumption (%)",
                                         value=25.0, step=5.0, key=f"cash_{name}")
            cash_rows.append({"Product": name, "Q3 gross take per $1 (¢)": rate,
                              "Illustrative incremental cash per $1 (¢)": round(rate * conversion / 100, 3)})
        st.table(cash_rows)
        st.caption("This calculation applies at constant Q3 unit pricing. It is separate from reported operating cash and from the revenue-multiple valuation.")
    st.markdown(f"[SEC 10-Q, operating metrics and cash flows]({FILING}) · [Q3 release]({RELEASE}) · [Product detail, slides 8–10]({DECK}#page=8)")
