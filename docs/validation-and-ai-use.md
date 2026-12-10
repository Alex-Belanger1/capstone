# FIGR capstone validation and AI use

## Locked changed-input record

The [student prediction](https://github.com/Alex-Belanger1/capstone/commit/c4c9945ab4f0af90c1ac6d6228025707a864e27e) was committed on December 9, 2026 at 4:33 p.m. ET and pushed before the run. The first attempt stopped at input validation. The app had converted 2.90% to a floating-point value just below the minimum. [Fix 34e257e](https://github.com/Alex-Belanger1/capstone/commit/34e257e) corrected the input conversion and preserved the baseline. The student then ran both cases in the app.

The only changed input was HELOC Connect gross take rate, from **3.15% to 2.90%** in all five forecast years and in the sizing stress. The November 16, 2026 replay price was $25.36. Loan volumes, 50% historical trend persistence, 7.5% year-five growth, 4.50× committee exit multiple, other product rates and committee limits were held fixed. The downside kept its separate slower-volume path and peer midpoint multiple in both runs.

| Output | 3.15% baseline | Prediction at 2.90% | Observed at 2.90% |
| --- | ---: | ---: | ---: |
| Five-year annualized stock return | 16.0% | About 13% | 14.7% |
| Maximum portfolio allocation as originally displayed | 1.13% | About 1.00% | 1.13% |
| Investment decision | Consider initiation after evidence review | Consider initiation with smaller maximum weight | Consider initiation after evidence review |

The reported return fell by about **1.3 percentage points**, compared with the predicted three points. The independent arithmetic check showed exit revenue falling from **$2,928.54M to $2,766.31M** and the exit price from **$53.27 to $50.32**. The change applies to one product's take rate. HELOC Connect still contributes about **77.4%** of year-five base-case volume. Volume compounds at the same rates in both runs. The fixed take-rate cut applies to each year's volume once, so it changes exit revenue without compounding as an additional annual volume loss. The annualized return converts the exit-to-entry price ratio into a five-year rate using the fifth root.

The downside present value fell from **$2.9253 to $2.8333 per share**. Under the same 1% portfolio loss budget the exact maximum weight fell from **1.1304% to 1.1258%**. The original app rounded both weights to 1.13%. The prediction captured the direction of the sizing effect but overestimated its magnitude.

The investment decision matched the prediction. At 2.90%, annualized return was above 10% and the margin-of-safety entry ceiling was **$28.12**, above the replay price of $25.36. The model still supports considering initiation after evidence review.

**Display correction after the run.** At the lower take rate, a holding at the originally displayed 1.13% would imply a 1.00375% portfolio loss. Both replays now show the calculated cap and a usable weight rounded down in 0.01-percentage-point increments. The usable weight is **1.13% at 3.15%** and **1.12% at 2.90%**. The correction affects the displayed trade increment. The original prediction, valuation and exact sizing calculation remain the evidence for the locked test.

## Purdue evidence review

The [downloaded evidence record](purdue-evidence-review.json) preserves the exact prompt, model response, reported API error, source links, citation check and student disposition. The two API paths returned HTTP 400, so the review used the course's manual protocol.

| AI and date | Use and disposition |
| --- | --- |
| Purdue GenAI Studio, `gpt-oss:120b`, December 9, 2026 at 2:22 p.m. ET | Challenged the link between a lower gross take rate and lower profitability. Alex marked the response **Qualify**. The HELOC-to-HELOC comparison supports the revenue input. Product costs and funding are needed before drawing a product-profitability conclusion. |
| Codex, December 7–10, 2026, including GPT-6.2 Sol for the final pass | Assisted with implementation, arithmetic checks, validation and drafting. Retained the verified calculations and tests. The forecast and exit premium remain scenario assumptions for human review. |

## Claim-to-evidence map

| Claim and decision use | Source, cutoff and units | Calculation and check | Reversal trigger |
| --- | --- | --- | --- |
| Marketplace volume can reach $84.5B in year five in the selected case | Q3 product disclosures and Q4 guidance available at the November 16 close. Volume in USD billions and take rates in percent. [Forecast inputs](../output/post-q3.md) | Annualized the $6.45B midpoint and fit separate log trends to five HELOC observations. The held-out error was 8.7% for Connect versus 24.3% for repeating the prior quarter. | New volume or mix falls short of the path or the Q4 guidance anchor changes. |
| The 4.50× case clears both entry hurdles at $25.36 | November 16 close, peer equity-to-sales ratios and Q3 disclosures available by that close. Equity value and sales denominators use USD. [Peer comparison](../output/peer-review.md) | Convert volume and take rates to revenue, apply the exit multiple, divide by 247.387M diluted shares, and calculate the five-year annualized return. The 3.50× sensitivity clears the 10% return hurdle and fails the margin-of-safety check. | A defensible multiple below about 3.83× at default growth, or an entry price above $29.77 at the selected case. |
| The downside budget caps a qualifying position at about 1.13% | November 16 close and November 6 share count, corporate downside in USD per share, mandate weights in percent. [Model output](../output/post-q3.md) · [Mandate](../START-HERE.md) | Pass the dated downside value and quote to the sizing function. A 50% stock loss at 2% weight uses exactly 1% of portfolio value. | An unverified quote, share count, or downside value requires review before sizing. |
| Use the product disclosures for the revenue assumption and defer system approval for allocation decisions | November product take rates and reported consolidated margins. December 9 manual review and saved disposition. [Evidence record](purdue-evidence-review.json) | Recheck source spans and surface the human qualification in the app. An altered quote fails citation validation. | Revisit system approval with independent support for the growth path, cash conversion and exit premium. |

## Three highest-priority failure modes

| Failure mode | Check and evidence | Response and owner |
| --- | --- | --- |
| Growth or take rates fall short | The 25-basis-point locked test reduced the return from 16.0% to 14.7%. One held-out Connect quarter gives limited support for five-year growth. | The analyst updates volumes and take rates after material issuer news and reruns both entry hurdles. |
| Exit premium compresses or cash conversion stays weak | A 3.50× exit fails the 10% entry discount at the replay price despite a 10.32% annualized return. The Purdue review established a limit on what take rates can say about profitability. | The committee keeps allocation approval deferred until it can defend a multiple and the cash conversion behind it. |
| A stale or inconsistent input crosses from valuation to sizing | Inverted downside and base values and a zero quote fail the sizing check. The exact $10B market-cap threshold uses the 2% issuer tier. | The analyst verifies issuer, cutoff, date, currency, per-share units, scenario ordering and code revision before rerunning. Any mismatch sends the result back for review. |

## Independent validation

| Check | Result |
| --- | --- |
| Corporate-to-portfolio handoff | The sizing function rejected a downside valuation above the base case and a zero quoted price. Neither input produced a position size. |
| Known-answer portfolio sizing | At a $10B market cap the issuer cap was 2%. Just above that threshold it was 4%. A 50% stock loss on a 2% position used exactly 1% of portfolio value. |
| Evidence guard | The saved Purdue response passed the citation check. Replacing one quote with an unsupported passage caused the check to reject it. |
| Saved review handoff | A new key-free session displayed `Qualify`, rechecked the source spans, and deferred allocation approval. Missing evidence and an altered quote failed the recorded-review check. Run the two checks with `python -m unittest discover -s tests -v`. |
| Clean replay | An isolated source snapshot and new virtual environment reproduced the $11.85 October base value, $53.27 November exit price and 1.13% sizing limit. It also reproduced the $50.32 exit price and 14.7% annualized return at the lower take rate. |

### December 10 clean-install log

The Codex verification used a temporary source snapshot on Windows with Python 3.10.11. It followed the README's virtual-environment, `pip install -r requirements.txt` and `streamlit run app.py` steps. The first dependency attempt stalled at PyPI. The shell's network sandbox reported a Windows TLS credential error. Retrying the same dependency installation with approved network access succeeded in **145.7 seconds**. `pip check` reported no broken requirements.

The loopback Streamlit server returned HTTP 200 in **1.8 seconds**. Startup, the saved-review tests and both historical replays took **16.2 seconds** in the new environment. The AI API key was unnecessary for the saved review and for both valuations. The [October output](../output/october-replay.md) and [November output](../output/post-q3.md) match the app's baseline results. The remaining allocation limitations are financial assumptions, including growth, cash conversion and the exit premium.
