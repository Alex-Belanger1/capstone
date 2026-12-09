"""Equity value to trailing reported revenue at the November 16, 2026 close."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Company:
    ticker: str
    role: str
    close: float
    shares_m: float
    fy25: float
    ytd26: float
    ytd25: float
    q3_26: float
    q3_25: float
    q3_profit: float

    @property
    def ltm_sales(self):
        return self.fy25 + self.ytd26 - self.ytd25

    @property
    def equity_sales(self):
        return self.close * self.shares_m / self.ltm_sales


FIGR = Company("FIGR", "Subject", 25.36, 225.538407, 506.865, 679.717, 346.952, 287.122, 156.365, 89.315)
UPST = Company("UPST", "Core · digital lending marketplace", 19.09, 98.908658, 1043.857, 1043.444, 747.767, 370.522, 277.105, 36.578)
TREE = Company("TREE", "Core · home equity referrals", 35.22, 14.044187, 1117.324, 984.277, 797.636, 343.588, 307.792, -72.4)
HAPN = Company("HAPN", "Cross-check · marketplace bank", 15.40, 115.202539, 998.848, 778.266, 732.377, 263.160, 266.231, 59.276)
SOFI = Company("SOFI", "Cross-check · diversified digital bank", 14.85, 1297.840447, 3613.354, 3704.143, 2588.303, 1385.099, 961.600, 241.0)
COMPANIES = (FIGR, UPST, TREE, HAPN, SOFI)

CORE_MIDPOINT = (UPST.equity_sales + TREE.equity_sales) / 2
BASE_EXIT_MULTIPLE = 4.50
LOWER_PREMIUM_MULTIPLES = (2.25, 3.50)


def render_peer_comps():
    import streamlit as st

    st.subheader("Peer valuations at the November 16 close")
    st.table([
        {"Ticker": company.ticker, "Comparison": company.role,
         "LTM sales ($M)": f"{company.ltm_sales:,.0f}",
         "Equity / sales": f"{company.equity_sales:.2f}×",
         "Q3 sales growth": f"{company.q3_26 / company.q3_25 - 1:+.1%}",
         "Q3 GAAP net margin": f"{company.q3_profit / company.q3_26:.1%}"}
        for company in COMPANIES
    ])
    st.caption("Sales follow each issuer's GAAP presentation. Bank net interest income and LendingTree's referral mix affect the comparison. Q3 margins include acquisition, credit, fair-value and impairment effects where applicable.")
