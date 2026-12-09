"""Post-Q3 2026 product-volume scenarios. Dollar values are USD billions.

Five quarterly observations span Q3 2025 through Q3 2026. The fitted
historical slopes and the judgment-based persistence and maturity settings
remain separately inspectable. Product inputs are rounded slide values.
"""

from math import exp, expm1, isfinite, log, log1p
from statistics import mean


PRODUCT_SOURCE = "https://investors.figure.com/static-files/0f18d691-6248-437d-bed0-67f1a5849ee5#page=8"
QUARTERS = ("Q3 2025", "Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026")
HELOC_HISTORY = {
    "HELOC Connect": (1.1, 1.5, 1.6, 2.8, 3.7),
    "HELOC Non-Connect": (1.3, 1.2, 1.3, 1.5, 1.4),
}
GROSS_RATE_RANGES = {
    "HELOC Connect": (0.029, 0.034),
    "HELOC Non-Connect": (0.050, 0.060),
    "RTL Connect": (0.015, 0.020),
    "DSCR": (0.035, 0.040),
}
Q4_VOLUME_RANGE = (6.2, 6.7)
Q4_GROSS_RATE_RANGE = (0.031, 0.034)
DEFAULT_CONNECT_GROSS_TAKE = mean(GROSS_RATE_RANGES["HELOC Connect"])


def fit_log_volume(volumes):
    """OLS on log quarterly levels; return the intercept and quarterly slope."""
    if len(volumes) < 3 or any(not isfinite(v) or v <= 0 for v in volumes):
        raise ValueError("Log-volume fit requires three or more positive finite observations.")
    times = range(len(volumes))
    center = mean(times)
    logs = [log(v) for v in volumes]
    slope = sum((t - center) * y for t, y in zip(times, logs)) / sum(
        (t - center) ** 2 for t in times
    )
    return mean(logs) - slope * center, slope


def growth_diagnostics():
    """Hold out Q3 2026, compare predicted levels with a last-quarter baseline."""
    rows = []
    for product, volumes in HELOC_HISTORY.items():
        _, slope = fit_log_volume(volumes)
        intercept, historical_slope = fit_log_volume(volumes[:-1])
        prediction = exp(intercept + historical_slope * (len(volumes) - 1))
        rows.append({
            "Product": product,
            "Annualized historical log trend (%)": 100 * expm1(4 * slope),
            "Held-out actual ($B)": volumes[-1],
            "Trend estimate ($B)": prediction,
            "Last-quarter baseline ($B)": volumes[-2],
            "Trend absolute error (%)": 100 * abs(prediction / volumes[-1] - 1),
            "Baseline absolute error (%)": 100 * abs(volumes[-2] / volumes[-1] - 1),
        })
    return rows


def q4_anchor():
    """Reconcile Q4 midpoint with management's $8B annual Kiavi run-rate."""
    kiavi_quarter = 8.0 / 4
    heloc_quarter = mean(Q4_VOLUME_RANGE) - kiavi_quarter
    heloc_total_q3 = sum(history[-1] for history in HELOC_HISTORY.values())
    result = {
        name: heloc_quarter * history[-1] / heloc_total_q3
        for name, history in HELOC_HISTORY.items()
    }
    # Q3 slide's rounded RTL and DSCR volumes are $0.6B and $0.1B.
    result["RTL Connect"] = kiavi_quarter * 6 / 7
    result["DSCR"] = kiavi_quarter / 7
    return result


def build_forecast(mature_growth=0.075, trend_weight=0.5, *, connect_gross_take=DEFAULT_CONNECT_GROSS_TAKE):
    """Forecast five annual periods from the annualized Q4 guidance run-rate.

    Apply the weight to the historical log-volume slope and the remainder to
    the mature log growth assumption. New Kiavi lines use the maturity rate
    immediately. Apply a logarithmic fade from year-one to year-five growth.
    """
    if not 0 <= trend_weight <= 1 or not 0 <= mature_growth < 1:
        raise ValueError("Use a trend weight from 0 to 1 and maturity from 0 to below 100%.")
    minimum, maximum = GROSS_RATE_RANGES["HELOC Connect"]
    if not minimum <= connect_gross_take <= maximum:
        raise ValueError("Use a HELOC Connect gross take rate from 2.90% to 3.40%.")
    gross_take_rates = {name: mean(bounds) for name, bounds in GROSS_RATE_RANGES.items()}
    gross_take_rates["HELOC Connect"] = connect_gross_take
    volume = {name: amount * 4 for name, amount in q4_anchor().items()}
    starting_growth = dict.fromkeys(volume, mature_growth)
    for name, history in HELOC_HISTORY.items():
        _, slope = fit_log_volume(history)
        starting_growth[name] = expm1(
            trend_weight * 4 * slope + (1 - trend_weight) * log1p(mature_growth)
        )
    results = []
    previous_total = sum(volume.values())
    for year in range(1, 6):
        products = {}
        for name, start in starting_growth.items():
            growth = start + (mature_growth - start) * log(year) / log(5)
            volume[name] *= 1 + growth
            rate = gross_take_rates[name]
            products[name] = {
                "volume_bn": volume[name], "growth": growth,
                "gross_take_rate": rate, "gross_take_bn": volume[name] * rate,
            }
        total = sum(volume.values())
        gross_take = sum(row["gross_take_bn"] for row in products.values())
        results.append({
            "year": year, "volume_bn": total, "gross_take_bn": gross_take,
            "gross_take_rate": gross_take / total, "growth": total / previous_total - 1,
            "products": products,
        })
        previous_total = total
    return results
