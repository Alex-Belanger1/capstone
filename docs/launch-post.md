# What would it take to buy FIGR? I built an app to find out

I used Codex to help build and test the app, check calculations, and draft this post. I used Purdue GenAI Studio to challenge an assumption about Figure's product economics.

I own the analysis and the decision. This project is for education and is not investment advice.

Figure Technology Solutions reported **135% year-over-year growth in loan marketplace volume** in Q3 2026. Over the same period, the share of loan volume it captured as gross revenue from its marketplace activities fell from **5.2% to 3.9%**. The business was processing much more volume, but each dollar of volume brought in less gross revenue on average. I wanted to know what that combination meant for the stock and how much a portfolio could afford to lose if the growth story disappointed. [Figure's Q3 results](https://investors.figure.com/news-releases/news-release-details/figure-technology-solutions-reports-third-quarter-2026-results)

## How the app reaches a decision

I built a Python app that takes a company valuation and runs it through a hypothetical investment committee's rules. The committee wants at least a **10% annualized return** over five years and a **10% discount to the model's present value** before it considers buying. The app also limits how much the portfolio can hold. For FIGR, the issuer cap is 2%. The downside case can impose a tighter cap because the committee will risk at most 1% of the portfolio on the position.

The app replays two decision dates. In October, the discounted cash flow model from my first project estimated a base value of **$11.85** at a market price of **$27.13**. That put FIGR on the watchlist. The November replay uses the Q3 filing, a different market price, and a five-year exit-multiple model. The two replays show how the decision evolved as both the available evidence and the valuation method changed. [October replay](../output/october-replay.md) · [November replay](../output/post-q3.md)

## Why I modeled the loan products separately

I estimated growth for HELOC Connect and non-Connect HELOCs using their reported quarterly volumes. The model carries some of the historical growth into the first forecast year and then gradually slows it. I also modeled the two loan products added with Kiavi. The resulting forecast moves from a **$25.8 billion annualized starting run rate** based on Q4 guidance to **$84.5 billion of annual volume in year five**. Even after growth slows, that is a large expansion to underwrite. The starting run rate and the future growth path are both assumptions I would revisit with more quarters of comparable data. [Forecast assumptions](../output/post-q3.md)

The product mix matters because Figure reported a **3.4% gross take rate** on HELOC Connect and **6.0%** on non-Connect HELOCs in Q3. I used Purdue GenAI Studio to review a claim that a shift toward Connect proved it was less profitable. I qualified the response. The HELOC comparison supports a lower take rate on Connect, but it takes product-level cost and funding data to judge profitability. The model uses the take rates to estimate revenue. [Product take rates](https://investors.figure.com/static-files/0f18d691-6248-437d-bed0-67f1a5849ee5#page=8) · [AI evidence review](purdue-evidence-review.json)

## What the test changed

Before running the take-rate test, I committed my prediction to GitHub. I expected a drop in HELOC Connect's gross take rate from **3.15% to 2.90%** to reduce the modeled annualized return from **16.0% to about 13.0%**. It fell to **14.7%**. The downside value also fell slightly. The original display rounded both position limits to **1.13%**. The app now rounds usable weights down, which gives **1.12%** at the lower take rate. The committee's decision held. I was right about the direction and overestimated the effect because the change affects the revenue earned on each dollar of Connect volume while the volume path stays fixed. [Prediction commit](https://github.com/Alex-Belanger1/capstone/commit/c4c9945ab4f0af90c1ac6d6228025707a864e27e) · [Test results](validation-and-ai-use.md)

## Where I landed

At the **$25.36** November 16 price, I would **consider initiating FIGR after evidence review**, with a position capped at about **1.13%**. The selected case gives a **$53.27** exit price at **4.50× sales**. At **3.50×**, the return still clears 10%, but the stock falls short of the margin-of-safety rule. That makes the premium I’m willing to assume at exit one of the most important parts of the decision. [November valuation](../output/post-q3.md) · [Peer comparison](../output/peer-review.md)

I would **defer approval of the app for allocation decisions**. The fresh install reproduced the model outputs and loaded my saved Purdue review. The committee can use those results to see what happens when an assumption changes. Before allocating capital, I would want stronger evidence that Figure can sustain the modeled growth and convert it into cash, and that it can earn the premium assumed at exit.

If you try the app, open the November replay and change just one assumption. Start with the Connect take rate and see whether the change moves the estimated return, the allowable position size, or the decision itself. [Run the app](../README.md) · [Decision memo](decision-memo.md)
