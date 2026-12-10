# FIGR investment committee memo

I used Codex to help build and test the app, check calculations, and draft this memo. I used Purdue GenAI Studio to challenge the link between product take rates and profitability.

I own the analysis and the decision. This project is for education and is not investment advice.

**To** Investment Committee · **From** Alex Belanger · **Decision date** November 16, 2026 close · **Horizon** Five years

## Recommendation

**Stock decision.** At the historical entry price of **$25.36**, consider initiating FIGR after evidence review. The selected case clears the mandate's 10% annualized return and 10% margin-of-safety hurdles. The modeled loss budget caps the position at **about 1.13% of the portfolio**, below the 2% issuer cap for a company of FIGR's size. Keep the position at zero until the committee can defend the growth and exit-multiple assumptions.

**System decision.** **Defer approval for allocation decisions.** Use the app to compare scenarios and test the mandate. The saved review and both replays worked from a fresh install. Before relying on the system for an allocation, independently substantiate the growth path, exit premium and how growth converts to cash. [Model output](../output/post-q3.md) · [Validation record](validation-and-ai-use.md)

## What changed after Q3

The October 16 replay said **watch** at $27.13 against a Project 1 base DCF value of $11.85. The November replay uses a new price, updated earnings and a five-year exit-multiple model. Q3 marketplace volume increased **135%** year over year, including $677M from Kiavi, while GAAP net revenue rose **84%** and gross take rate fell from **5.2% to 3.9%**. Those results support testing higher volume growth and lower revenue per dollar of volume together. I use product take rates to forecast revenue and leave product-level profitability open until costs and funding can be verified. [October replay](../output/october-replay.md) · [Q3 earnings release](https://investors.figure.com/news-releases/news-release-details/figure-technology-solutions-reports-third-quarter-2026-results) · [Q3 filing](https://www.sec.gov/Archives/edgar/data/2064124/000162828026074112/figr-20260930.htm) · [Purdue review](purdue-evidence-review.json)

## Valuation and allocation

The selected growth case takes annual marketplace volume from a **$25.8B run rate** based on Q4 guidance to **$84.5B** in year five. The **4.50× equity-to-sales** assumption is above SoFi's observed 4.08× and below FIGR's 6.81× at the replay date. It assumes FIGR sustains enough growth and cash conversion to deserve a premium at exit. I assume no dividends and use 247.387M diluted shares at exit. [Forecast and assumptions](../output/post-q3.md) · [Peer comparison](../output/peer-review.md)

| Scenario | Exit price | Five-year annualized return | Mandate result at $25.36 |
| --- | ---: | ---: | --- |
| Slower volume and peer midpoint at 0.89× | $4.71 | −28.58% | Position-sizing stress |
| Default volume at 2.25× | $26.64 | 0.99% | Falls short of both entry hurdles |
| Default volume at 3.50× | $41.43 | 10.32% | Clears return hurdle only |
| Selected case at 4.50× | $53.27 | 16.00% | Clears both entry hurdles |

The selected exit price discounts to **$33.08** at the 10% return hurdle. Applying the 10% margin of safety gives a **$29.77 maximum entry price**. For sizing, the stress exit discounts to about **$2.93 per share**. Comparing that with $25.36 gives a modeled stock loss of about 88.5%. A position of roughly 1.13% therefore uses the mandate's **1% portfolio loss budget** with the rest of the portfolio held flat. [Model output](../output/post-q3.md)

## Conditions and what would reverse the decision

The locked test lowered HELOC Connect's gross take rate from **3.15% to 2.90%**. Annualized return fell from **16.0% to 14.7%** and the exact position limit edged lower. Both weights showed **1.13%** during the original run. The corrected display rounds the usable limits down to **1.13% and 1.12%**, respectively. The investment decision held. Under the default volume path, a defensible exit multiple below about **3.83×** would fail at least one entry hurdle at $25.36. A higher entry price, weaker volume or take rates, or evidence of deteriorating funding or credit should trigger a new valuation and sizing check. The system estimates scenario losses from a single holding. Actual drawdowns, product-level profitability, and portfolio-wide stress require additional evidence. [Locked test and validation](validation-and-ai-use.md) · [November valuation](../output/post-q3.md)
