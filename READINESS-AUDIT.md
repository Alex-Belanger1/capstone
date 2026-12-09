# Capstone readiness audit

Workspace reviewed December 7, 2026. The files below are evidence of local work. The Brightspace deadline, grades, submission receipts, and Purdue GenAI Studio account access were outside this audit.

| Existing work | Verified here | Capstone implication |
| --- | --- | --- |
| [Project 1 FIGR](../Figure%20Technology%20Solutions/02%20Project%201%20-%20FIGR%20Build/README.md) | The integrated DCF, comps, source map, dated inputs and decision materials exist. Reran `run_validation.py` and `validate_comps.py` successfully under Python 3.10, including the known answer, bridge, sensitivity and peer checks. | Reuse the corporate model. The prior analysis used an October 16, 2026 price and a Q2 statement basis. Label that history or refresh all decision-critical inputs consistently and revisit the lender valuation caveat. |
| [Project 2 Meridian](../Project%202/README.md) | Streamlit app, mandate checks, outputs, source lineage, backtest and cold-run record exist. Reran `evaluate.py` and `backtest.py` successfully. The frozen holdout output still reports rejection of the FEDFUNDS overlay. Streamlit browser operation was documented in the old cold-run log and was outside this rerun. | Reuse the app shell and applicable check patterns. The old vehicle universe allows four named ETFs. A FIGR screen requires an explicitly different mandate or explicit treatment of the restriction. Keep the old overlay result and its ETF data out of the FIGR decision unless materially relevant. Verify any redistributed source data rights. |
| [Project 1 submission record](../Figure%20Technology%20Solutions/02%20Project%201%20-%20FIGR%20Build/06%20Submission%20Bundle/submission-manifest.md) | Local record flags an older retrospective Edition A and pending recording, transcripts, and receipt checks. | These are prior-project items. The current capstone specifications allow reuse and repair of the analysis without reopening Project 1. |
| [Project 2 submission record](../Project%202/docs/submission-manifest.md) | Local manifest has three video links and transcripts. It lists original durations of 3:08, 5:49, and 5:17 against Project 2 limits of 3:00, 5:00, and 5:00. Final playback, trims, and receipt were not verified. | Record three new capstone videos. The earlier recordings and timing issue do not block reuse of the app. |
| Labs and Week 15 | Local provenance, point-in-time, and portfolio/stress work can support validation. No student capstone integration, capstone lock, or capstone submission bundle was located. The local Week 15 course copy contains older checkpoint language that the current GitHub version omits. | Catch up on the unfinished integration and evidence work inside the capstone. The published Week 15–16 studios do not carry separate points. |

## What still has to be created

| Rubric criterion | Evidence needed in the capstone |
| --- | --- |
| Decision usefulness (60) | One intended user and action, horizon and constraints, committee ask, and two distinct recommendations. Document genuine early-to-final changes or why the decision held where relevant. |
| Traceability (60) | Evidence graph and interface contract linking sources, dates, units, transformations, exclusions and model versions to the claims. Cover data revisions, reuse rights and privacy where relevant. |
| Financial soundness (80) | Valuation and investable portfolio implications, correct units and bridge, meaningful benchmark, scenarios and decision thresholds, plus risks and reversal triggers. |
| Technical execution (60) | One runnable web app, pinned dependencies, safe credentials and input handling, and a reviewer-visible result from the integrated run. |
| Validation (100) | New capstone GitHub-locked AI-off prediction and run, independent finance known answer and sensitivity, cross-component failure, AI guard and human challenge, and README-only cold-run evidence. The two prior-project locked records are examples of the format. |
| Communication (40) | Reconciled memo, validation record, launch-post draft, README, manifest, three separate videos and corrected transcripts. Confirm grading access and Brightspace receipt. |

Prior-project code is ready to start from. The high-impact open items are the corporate-to-investment handoff, the AI evidence gate, and the new test and submission evidence. [Capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md) · [Current Week 15 handout](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-15/student-handout.md)
