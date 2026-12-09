# FIN 43900 capstone work plan

## The project in plain English

Build one Python web app that helps an investment committee make one decision. The corporate analysis must feed a number or state into the investment analysis that affects the decision. Tell the committee what action to take and under what conditions, and whether it should approve, revise, defer, or reject the app for decision use.

## Proposed build

Use the FIGR valuation and scenario engine from Project 1 and adapt the Streamlit interface and portfolio checks from Project 2. The pilot question is whether an illustrative investment committee starting with zero direct exposure to FIGR should initiate a position in its equity sleeve, keep FIGR on a watchlist, or decline it. Compare the proposed purchase with keeping zero direct FIGR exposure. Use the hypothetical mandate below.

### Decision date and reused inputs

The app now also includes a November 16 post-Q3 decision. Its filing, growth paths, five-year exit multiples, committee action and system-review status are in the [post-Q3 results](output/post-q3.md). Use the October replay to establish the original baseline and the November replay to evaluate the new evidence.

- Replay the decision at the October 16, 2026 regular-session close using the original Project 1 data. The source map records the $27.13 Class A closing price, Q2 2026 financial statements, and separately dated July financing and September Kiavi events. Treat the run as historical and preserve that information cutoff.
- Project 1 uses 224.378 million basic common shares observed August 7, 2026. At the $27.13 price that gives an approximate $6.09 billion equity market cap, placing FIGR in the 2% tier on that convention. Carry the share-count date and method into the evidence record.
- Use a minimum planned holding period of one year and a five-year target holding period. The October replay uses the Project 1 DCF. The post-Q3 model measures the five-year return from the November 16, 2026 close to November 16, 2031. The selected case values the exit at 4.50× projected trailing revenue and assumes zero dividends. A thesis break or mandate breach can justify an earlier exit, including during the first year.
- Reuse Project 1's `02 Evidence and Sources/source-map.md`, `03 Model/figr_integrated_model.py` and `03 Model/visible-model-output.md`. The local Project 2 baseline is commit `bc15cdf3ca4dbf4ec009cdcdf8d31799c3b38b1e`; its `app.py` and `mandate_checks.py` are the starting points.

### Committee mandate

- **Position limit.** For a single stock, cap the total direct issuer weight at 2% of portfolio value when equity market cap is $10 billion or less and 4% when it is above $10 billion. Count existing direct holdings in the same issuer. Use unrounded equity market cap as of the decision cutoff. The lower cap at the exact cutoff is a working assumption.
- **Scenario loss limit.** The proposed total position's modeled downside loss can be at most 1% of total portfolio value. For a long position, calculate the downside loss fraction from the entry price to the downside valuation, floored at zero. Multiply it by the full position weight to get the estimated loss contribution. The maximum eligible weight is the smaller of the market-cap-based position cap and 1% divided by the downside loss fraction. If the modeled loss fraction is zero, use the market-cap-based cap. The calculation assumes the rest of the portfolio is flat and applies to this position's contribution.
- **Margin of safety.** Before considering a buy, require a price at least 10% below the as-of base-case intrinsic value per share. The market price must be at most 90% of that value.
- **Base-case return hurdle.** Before considering a buy, require a modeled base-case annualized return of at least 10% over the five-year target hold. Estimate the return from the entry price and holding-period cash flows. The post-Q3 replay discounts the same exit price at 10% and applies an additional 10% entry discount for the margin-of-safety check.
- **Review and monitoring.** Send missing or inconsistent price, market-cap, or valuation evidence to review. Rerun the screen after material issuer news.

Pass the corporate downside valuation per share and matching dated price to the investment screen. The screen can calculate the position's stressed contribution to portfolio loss and apply the committee's limits. Show what would reverse the decision. Treat DCF outputs as scenario estimates, with the lender cash and funding classification caveat carried forward from Project 1.

Use one Purdue GenAI Studio call to interpret a public filing excerpt about a material risk, such as funding treatment. Require evidence IDs and exact supporting excerpts from the supplied text. Have the reviewer confirm that the excerpt supports the interpretation before it can clear the evidence check for system approval. Keep valuation math and allocation limits deterministic. Record one real AI output that was challenged or corrected and why. If the API fails, retain the exact prompt, pasted output, and your validation under the course's manual protocol. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/)

## Work order

1. **Complete.** The decision scope and original Project 1 inputs are documented above.
2. **Complete.** Both replays, the valuation-to-sizing handoff, the peer review and the evidence panel are implemented. After HTTP 400 responses from the API, Alex ran the manual Purdue protocol and recorded a Qualify disposition. The export preserves the exact prompt, response and human review. [Purdue evidence record](docs/purdue-evidence-review.json)
3. Once the interface and test harness are ready, Alex writes the changed-input prediction independently with AI off. Record the exact field and old/new values with units, expected direction through each component, expected decision effect, timestamp, and cited reasoning. Commit and push the prediction to GitHub before execution and preserve the commit URL. Run the locked test with AI closed. Preserve before/after output, actual decision effect, and the reason for any mismatch or unchanged action. Resume AI work after recording that evidence.
4. Run a separate cross-component contradiction or shared-input failure test. Validate finance known answers and sensitivities, AI output (including the guard's failure path), and the full README-only run on a clean machine. Capture visible executed output showing as-of date, material inputs, range, and both decisions. Record cold-run environment, command, elapsed time, first failure and response, and output location.
5. Finish the decision memo, validation and AI-use record, launch-post draft, and manifest. Keep a claim-to-evidence table and exactly three decision-critical failure modes with tests, responses, and owners. Document accepted, corrected, and rejected AI contributions with tool, exposed model/version, and date. Include Codex's planning and audit assistance in the development disclosure.
6. Record the three distinct face-on-camera videos after the numbers stabilize. Correct the transcripts against the actual recordings and check links signed out. Check instructor GitHub access, attach the same Markdown files in Brightspace, and open the submission receipt.

## Submission checklist

- One accessible GitHub repo with the README, runnable Python app, dependency file, source/lineage, visible executed output, and an empty-variable `.env.example` if needed.
- `docs/decision-memo.md`, `docs/validation-and-ai-use.md` including the Locked Changed-Input Record, and `docs/launch-post.md` of about 800 words. Attach the matching Markdown files in Brightspace. Publishing the launch post is optional.
- Three separate Unlisted or Public YouTube videos with corrected captions/transcripts. Link or attach the corrected transcripts and keep plain-text copies in the repo. Video 1 covers building with AI and a checked AI output (6:00 max). Video 2 covers architecture, finance logic, reproducibility and the highest-risk test (10:00 max). Video 3 opens with the app running live and presents the committee decision (8:00 max).
- Open the README, memo, each video and the launch post by naming the AI used and how, stating that you own the analysis and decision, and saying that it is for education and provides no investment advice.
- Complete the 14-row manifest with stable GitHub locations for artifacts, YouTube video links, video titles/durations and timestamp indices, access checks, frozen revision, and the AI component's file/function plus validation pointer. Keep the research-evolution row marked inapplicable if using the shared template. Deployment is optional.

Edition A and Edition B are private working notes for your own comparison. The current brief, checklist, and November 10 ruling remove the capstone Edition A submission checkpoint. Keep any genuine existing notes and date new work accurately. Week 15–16 studios and the separate Week 15 fresh-case exercise are formative. The capstone keeps its own independent Locked Changed-Input Record.

[Capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md) · [Week 15 handout](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-15/student-handout.md) · [Week 16 guide](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-16/capstone-submission-week.md) · [Student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md) · [Submission architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md)
