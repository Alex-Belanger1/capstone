"""Integrated five-year pro-forma and FCFF DCF for Figure Technology Solutions.

All amounts are USD millions unless stated otherwise.  This is a transparent
classroom model, not investment advice.  It preserves the recovered labs'
lender-specific caveat: reported lending and funding cash flows are not used
mechanically as FCFF.  Run: py figr_integrated_model.py
"""

from math import isclose


YEARS = range(2026, 2031)
TAX_RATE = 0.21

# FY2025 audited opening balance sheet and income-statement base (USD millions).
# The forecast incorporates Q2 2026 trends through labelled forecast assumptions.
OPENING = {
    "revenue": 506.865,
    "lender_operating_assets": 1119.382,
    "cash": 1198.141,
    "other_liabilities": 523.088,
    "debt": 557.237,
    "equity": 1237.198,
}

# Current standard bridge inputs, separate from the FY2025 pro-forma opening.
# These values are documented in ../02 Evidence and Sources/standard-enterprise-to-equity-bridge.md.
BRIDGE = {
    "cash": 1447.511,
    "debt": 1562.995,
    "noncontrolling_interests": 0.0,
    "basic_shares": 224.378,
}

# Q2 2026 operating-driver starting point. The half-year consumer marketplace
# volume is annualized solely as a forecast starting convention, not guidance.
# "Other revenue" is the residual needed to reconcile volume x take rate to the
# annualized H1 net-revenue run rate.
OPERATING_DRIVER_START = {
    "consumer_marketplace_volume": 14.322,  # USD billions: 2 x $7.161bn H1 2026
    "net_take_rate": 0.037,  # H1 2026 selected metric
    "other_revenue": 255.3,  # USD millions; $785.2m run rate less volume x take rate
}

# Net operating-asset investment is deliberately forecast as a small, explicit
# share of incremental revenue rather than imported from reported CFO.  The
# separate operating-asset and liability changes preserve balance-sheet
# articulation while exposing the assumption to challenge.
CASES = {
    "downside": {
        "volume_growth": {2026: -0.15, 2027: 0.20, 2028: 0.15, 2029: 0.10, 2030: 0.07},
        "net_take_rate": {2026: 0.035, 2027: 0.034, 2028: 0.0335, 2029: 0.033, 2030: 0.0325},
        "other_revenue_growth": {2026: 0.00, 2027: 0.10, 2028: 0.08, 2029: 0.06, 2030: 0.05},
        "ebit_margin": 0.26,
        "asset_investment_per_revenue": 0.90,
        "liability_funding_per_revenue": 0.70,
        "debt_funding_per_revenue": 0.45,
        "pre_tax_debt_cost": 0.085,
        "wacc": 0.145,
        "terminal_growth": 0.025,
    },
    "base": {
        "volume_growth": {2026: 0.00, 2027: 0.35, 2028: 0.25, 2029: 0.18, 2030: 0.12},
        "net_take_rate": {2026: 0.037, 2027: 0.0365, 2028: 0.036, 2029: 0.0355, 2030: 0.035},
        "other_revenue_growth": {2026: 0.00, 2027: 0.20, 2028: 0.15, 2029: 0.12, 2030: 0.10},
        "ebit_margin": 0.305,
        "asset_investment_per_revenue": 0.90,
        "liability_funding_per_revenue": 0.75,
        "debt_funding_per_revenue": 0.60,
        "pre_tax_debt_cost": 0.075,
        "wacc": 0.1318,
        "terminal_growth": 0.03,
    },
    "upside": {
        "volume_growth": {2026: 0.15, 2027: 0.45, 2028: 0.35, 2029: 0.25, 2030: 0.16},
        "net_take_rate": {2026: 0.038, 2027: 0.038, 2028: 0.0375, 2029: 0.037, 2030: 0.0365},
        "other_revenue_growth": {2026: 0.10, 2027: 0.30, 2028: 0.25, 2029: 0.18, 2030: 0.12},
        "ebit_margin": 0.33,
        "asset_investment_per_revenue": 0.85,
        "liability_funding_per_revenue": 0.75,
        "debt_funding_per_revenue": 0.65,
        "pre_tax_debt_cost": 0.07,
        "wacc": 0.12,
        "terminal_growth": 0.03,
    },
}


def opening_balance_check() -> float:
    return OPENING["lender_operating_assets"] + OPENING["cash"] - (
        OPENING["other_liabilities"] + OPENING["debt"] + OPENING["equity"]
    )


def project(case_name: str) -> list[dict]:
    """Create linked FY2026E-FY2030E statements for one named case."""
    assumptions = CASES[case_name]
    prior = OPENING.copy()
    prior.update(OPERATING_DRIVER_START)
    output: list[dict] = []

    for year in YEARS:
        volume = prior["consumer_marketplace_volume"] * (1 + assumptions["volume_growth"][year])
        take_rate = assumptions["net_take_rate"][year]
        other_revenue = prior["other_revenue"] * (1 + assumptions["other_revenue_growth"][year])
        volume_linked_revenue = volume * 1000 * take_rate
        revenue = volume_linked_revenue + other_revenue
        revenue_change = revenue - prior["revenue"]
        operating_expense = revenue * (1 - assumptions["ebit_margin"])
        ebit = revenue - operating_expense
        debt = prior["debt"] + revenue_change * assumptions["debt_funding_per_revenue"]
        average_debt = (prior["debt"] + debt) / 2
        interest_expense = average_debt * assumptions["pre_tax_debt_cost"]
        pretax_income = ebit - interest_expense
        taxes = max(0.0, pretax_income) * TAX_RATE
        net_income = pretax_income - taxes
        nopat = ebit * (1 - TAX_RATE)

        operating_assets = prior["lender_operating_assets"] + (
            revenue_change * assumptions["asset_investment_per_revenue"]
        )
        other_liabilities = prior["other_liabilities"] + (
            revenue_change * assumptions["liability_funding_per_revenue"]
        )
        operating_asset_investment = operating_assets - prior["lender_operating_assets"]
        operating_liability_funding = other_liabilities - prior["other_liabilities"]
        net_operating_asset_investment = operating_asset_investment - operating_liability_funding
        fcff = nopat - net_operating_asset_investment
        net_borrowing = debt - prior["debt"]
        after_tax_interest = interest_expense * (1 - TAX_RATE)
        fcfe = fcff - after_tax_interest + net_borrowing
        cash = prior["cash"] + fcfe
        equity = prior["equity"] + net_income

        state = {
            "year": year,
            "consumer_marketplace_volume": volume,
            "net_take_rate": take_rate,
            "volume_linked_revenue": volume_linked_revenue,
            "other_revenue": other_revenue,
            "revenue": revenue,
            "operating_expense": operating_expense,
            "ebit": ebit,
            "interest_expense": interest_expense,
            "taxes": taxes,
            "net_income": net_income,
            "nopat": nopat,
            "lender_operating_assets": operating_assets,
            "cash": cash,
            "other_liabilities": other_liabilities,
            "debt": debt,
            "equity": equity,
            "operating_asset_investment": operating_asset_investment,
            "operating_liability_funding": operating_liability_funding,
            "net_operating_asset_investment": net_operating_asset_investment,
            "fcff": fcff,
            "net_borrowing": net_borrowing,
            "after_tax_interest": after_tax_interest,
            "fcfe": fcfe,
        }
        assert_articulation(state)
        output.append(state)
        prior = {**prior, **state}
    return output


def assert_articulation(state: dict) -> None:
    assets = state["lender_operating_assets"] + state["cash"]
    liabilities_and_equity = state["other_liabilities"] + state["debt"] + state["equity"]
    gap = assets - liabilities_and_equity
    if not isclose(gap, 0.0, abs_tol=0.05):
        raise ValueError(f"FY{state['year']}E balance-sheet check failed: {gap:.3f}")
    if state["cash"] < 0:
        raise ValueError(f"FY{state['year']}E cash is negative: {state['cash']:.1f}")


def value_dcf(projections: list[dict], case_name: str) -> dict:
    """Value FCFF using the current standard bridge and the case's WACC/growth."""
    assumptions = CASES[case_name]
    if assumptions["terminal_growth"] >= assumptions["wacc"]:
        raise ValueError("Terminal growth must remain below WACC.")
    if projections[-1]["fcff"] <= 0:
        raise ValueError("Terminal FCFF is not positive; terminal value is invalid.")

    pv_explicit = sum(
        state["fcff"] / (1 + assumptions["wacc"]) ** index
        for index, state in enumerate(projections, start=1)
    )
    terminal_value = projections[-1]["fcff"] * (1 + assumptions["terminal_growth"]) / (
        assumptions["wacc"] - assumptions["terminal_growth"]
    )
    pv_terminal = terminal_value / (1 + assumptions["wacc"]) ** len(projections)
    enterprise_value = pv_explicit + pv_terminal
    equity_value = enterprise_value + BRIDGE["cash"] - BRIDGE["debt"] - BRIDGE["noncontrolling_interests"]
    per_share = equity_value / BRIDGE["basic_shares"]
    return {
        "pv_explicit": pv_explicit,
        "terminal_value": terminal_value,
        "pv_terminal": pv_terminal,
        "enterprise_value": enterprise_value,
        "equity_value": equity_value,
        "per_share": per_share,
        "terminal_value_share": pv_terminal / enterprise_value,
    }


def print_table(title: str, rows: list[tuple[str, str]], projections: list[dict]) -> None:
    print(f"\n{title}")
    print(f"{'Line':<39}" + "".join(f"{item['year']}E".rjust(13) for item in projections))
    for label, key in rows:
        multiplier = 100 if key == "net_take_rate" else 1
        print(f"{label:<39}" + "".join(f"{item[key] * multiplier:>13,.1f}" for item in projections))


def print_case(case_name: str) -> dict:
    projections = project(case_name)
    valuation = value_dcf(projections, case_name)
    print(f"\n{'=' * 78}\n{case_name.upper()} CASE")
    print_table(
        "Operating Drivers",
        [
            ("Consumer marketplace volume ($bn)", "consumer_marketplace_volume"),
            ("Net take rate (%)", "net_take_rate"),
            ("Volume-linked revenue", "volume_linked_revenue"),
            ("Other revenue", "other_revenue"),
        ],
        projections,
    )
    print_table(
        "Income Statement (USD millions)",
        [
            ("Revenue", "revenue"),
            ("Operating expense", "operating_expense"),
            ("EBIT", "ebit"),
            ("Interest expense", "interest_expense"),
            ("Taxes", "taxes"),
            ("Net income", "net_income"),
        ],
        projections,
    )
    print_table(
        "Balance Sheet (USD millions)",
        [
            ("Lender / operating assets", "lender_operating_assets"),
            ("Cash", "cash"),
            ("Other operating liabilities", "other_liabilities"),
            ("Debt / funding", "debt"),
            ("Equity", "equity"),
        ],
        projections,
    )
    print_table(
        "Cash Flow and FCFF (USD millions)",
        [
            ("NOPAT", "nopat"),
            ("Net operating-asset investment", "net_operating_asset_investment"),
            ("FCFF", "fcff"),
            ("After-tax interest", "after_tax_interest"),
            ("Net borrowing", "net_borrowing"),
            ("FCFE / change in cash", "fcfe"),
        ],
        projections,
    )
    print("\nArticulation checks")
    for state in projections:
        gap = state["lender_operating_assets"] + state["cash"] - state["other_liabilities"] - state["debt"] - state["equity"]
        print(f"FY{state['year']}E balance-sheet gap: {gap:.1f}; cash: {state['cash']:.1f}")
    print("\nDCF and current standard bridge")
    print(f"PV of explicit FCFF: ${valuation['pv_explicit']:,.1f}m")
    print(f"PV of terminal value: ${valuation['pv_terminal']:,.1f}m")
    print(f"Enterprise value: ${valuation['enterprise_value']:,.1f}m")
    print(f"Equity value: ${valuation['equity_value']:,.1f}m")
    print(f"Value per current basic share: ${valuation['per_share']:,.2f}")
    print(f"Terminal-value share of EV: {valuation['terminal_value_share']:.1%}")
    return valuation


def main() -> None:
    opening_gap = opening_balance_check()
    if not isclose(opening_gap, 0.0, abs_tol=0.05):
        raise ValueError(f"FY2025A opening balance sheet is not balanced: {opening_gap:.3f}")
    print("FIGR integrated pro-forma and FCFF DCF")
    print("FY2025A opening balance-sheet check: PASS")
    print("Financial-statement basis: FY2025A plus Q2 2026 trend-informed assumptions.")
    print("Q3 preliminary operating data is not used in the financial-statement calculations.")
    results = {name: print_case(name) for name in ("downside", "base", "upside")}
    print("\nValuation range summary")
    for name, result in results.items():
        print(f"{name.title():<10} EV ${result['enterprise_value']:>8,.1f}m | Equity ${result['equity_value']:>8,.1f}m | ${result['per_share']:>6.2f}/share")


if __name__ == "__main__":
    main()
