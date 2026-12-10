"""Post-Q3 five-year equity exit-multiple sensitivity, in USD millions."""

from datetime import date
from math import isfinite

from peer_comps import (
    BASE_EXIT_MULTIPLE, CORE_MIDPOINT, FIGR, LOWER_PREMIUM_MULTIPLES, UPST, render_peer_comps,
)
from screen import Valuation, screen_position

ENTRY = FIGR.close
BASIC_SHARES_M = FIGR.shares_m
EXIT_SHARES_M = 247.387034
HURDLE = 0.10
Q3_REVENUE_M = 287.122
Q3_GROSS_TAKE_M = 227.3
FILING = "https://www.sec.gov/Archives/edgar/data/2064124/000162828026074112/figr-20260930.htm"
PRICE_SOURCE = "https://stockanalysis.com/stocks/figr/history/"


def exit_case(rows, multiple):
    if len(rows) != 5 or not isfinite(multiple) or multiple <= 0:
        raise ValueError("Use five consecutive annual projections and a positive equity/revenue multiple.")
    gross = [row["gross_take_bn"] * 1000 for row in rows]
    if any(not isfinite(value) or value <= 0 for value in gross):
        raise ValueError("Projected annual gross take dollars must be finite and positive.")

    # LTM through the Nov 16, 2031 exit straddles FY2030 and FY2031.
    # Approximate even production within each fiscal year.
    fy31_weight = (date(2031, 11, 16) - date(2030, 12, 31)).days / 365
    exit_gross = gross[-1] * fy31_weight + gross[-2] * (1 - fy31_weight)
    residual = 4 * (Q3_REVENUE_M - Q3_GROSS_TAKE_M)
    revenue = exit_gross + residual
    exit_price = multiple * revenue / EXIT_SHARES_M
    return {
        "multiple": multiple,
        "exit_revenue_m": revenue,
        "exit_price": exit_price,
        "cagr": (exit_price / ENTRY) ** (1 / 5) - 1,
        "discounted_value": exit_price / (1 + HURDLE) ** 5,
        "required_multiple": ENTRY * (1 + HURDLE) ** 5 * EXIT_SHARES_M / revenue,
    }


def render_exit_valuation(rows, *, connect_gross_take):
    import streamlit as st
    from growth_forecast import build_forecast

    stress = exit_case(
        build_forecast(mature_growth=0.05, trend_weight=0.0, connect_gross_take=connect_gross_take),
        CORE_MIDPOINT,
    )
    upstart = exit_case(rows, UPST.equity_sales)
    base = exit_case(rows, BASE_EXIT_MULTIPLE)
    current_figr = exit_case(rows, FIGR.equity_sales)
    lower_premiums = [
        ("Selected volume · lower exit multiple", exit_case(rows, multiple))
        for multiple in LOWER_PREMIUM_MULTIPLES
    ]
    st.subheader("Five-year exit valuation")
    st.write("November 16, 2026 close · $25.36 per share · November 16, 2031 exit")
    st.table([
        {"Scenario": label, "Equity / sales": f"{case['multiple']:.2f}×",
         "Exit LTM revenue ($m)": f"{case['exit_revenue_m']:,.0f}",
         "Exit price": f"${case['exit_price']:.2f}",
         "Annualized return": f"{case['cagr']:.1%}",
         "Present value at 10%": f"${case['discounted_value']:.2f}"}
        for label, case in [
            ("Slower volume · core peer midpoint", stress),
            ("Selected volume · updated Upstart multiple", upstart),
            *lower_premiums,
            ("Selected volume · 4.50× committee case", base),
            ("Selected volume · FIGR retains its November multiple", current_figr),
        ]
    ])
    if stress["discounted_value"] > base["discounted_value"]:
        st.warning("The selected case falls below the designated stress case. Review the scenario ordering before sizing.")
        return
    values = Valuation("FIGR", date(2026, 11, 16), ENTRY, BASIC_SHARES_M, date(2026, 11, 6),
                       stress["discounted_value"], base["discounted_value"], current_figr["discounted_value"])
    screen = screen_position(values)
    action = "Consider initiation after evidence review" if screen.margin_passes and base["cagr"] >= HURDLE else "Watch / do not initiate"
    st.write(f"**{action}.** The base case needs a {base['required_multiple']:.2f}× exit multiple to earn "
             f"10% annually and {base['required_multiple'] / .90:.2f}× to clear both entry hurdles at the replay price. "
             f"Its 10% margin-of-safety entry ceiling is ${screen.maximum_entry_price_by_valuation:.2f}. "
             "System approval requires separate review.")
    st.metric("Maximum usable position under risk limits", f"{screen.usable_weight:.2%}")
    st.caption(f"Calculated cap: {screen.maximum_weight:.6%}. The {screen.issuer_weight_cap:.0%} issuer cap and "
               "1% portfolio loss budget apply. Usable weights round down in 0.01-percentage-point increments.")
    with st.expander("Exit multiple, dilution and cash conversion assumptions"):
        st.write("Q3 gross take of $227.3m reconciles to $287.122m of GAAP net revenue with a $59.822m residual. "
                 "The model holds that residual at $239.288m annually. It includes servicing, interest and valuation items. "
                 "It adds no growth premium for those items. November exit LTM sales interpolate fiscal years 2030 and 2031.")
        render_peer_comps()
        st.write("The selected 4.50× exit assumes FIGR earns a premium to SoFi through durable growth and cash conversion. "
                 "The 2.25× and 3.50× cases show lower premiums. FIGR's own November multiple shows the effect of retaining its starting valuation.")
        st.write("Exit share count holds the Q3 diluted share proxy at 247.387m. Market cap uses 225.538m basic shares "
                 "across all three common classes on November 6. Zero distributions and no incremental net dilution are assumptions. "
                 "A 10% larger exit share count reduces all exit prices by 9.1%. Discounting the exit price at the 10% "
                 "committee hurdle values equity today. The additional 10% entry discount makes the two tests related.")
        st.write("Nine-month incremental GAAP revenue divided by incremental marketplace volume was "
                 f"{(679.717-346.952)/(12957.483-5672.576)*100:.2f} cents per additional dollar of volume. "
                 f"The corresponding operating cash flow ratio was {(105.653-82.735)/(12957.483-5672.576)*100:.2f} cents. "
                 "Both are historical consolidated changes. The cash flow statement includes loan purchases, originations "
                 "and sales, so funding timing and mix influence the result. Product-level cash costs and reinvestment "
                 "would be required to attribute cash conversion to individual products.")
        st.markdown(f"[Q3 share count, cash flows and revenue]({FILING}) · [November close]({PRICE_SOURCE})")
