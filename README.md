# FIGR Committee Screen

I used Codex to help build and test the app, check calculations, and draft the project documents. I used Purdue GenAI Studio to challenge an assumption about Figure's product economics.

I own the analysis and the decision. This project is for education and is not investment advice.

The app evaluates FIGR for a hypothetical long-term equity committee with zero initial direct exposure. The sidebar offers the October 16 Project 1 replay and a November 16 post-earnings replay. The latter adds reported product economics, historical log-volume fits, a mix-weighted take rate, a five-year equity exit multiple and a Purdue evidence review.

## Run locally

From this directory with Python 3.10:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL shown by Streamlit. The October replay opens first and should show a **$11.85** base valuation. Select **November 16 · post-Q3 → Five-year model** for the main decision. At the default **3.15%** take rate, the 4.50× committee case shows a **$53.27** exit price, **16.0%** annualized return, and **1.13%** maximum position. The app shows both the conditional stock recommendation and the decision to defer approval of the system for allocations. [October output](output/october-replay.md) · [November output](output/post-q3.md)

Both replays show the calculated exposure cap and a usable weight rounded down to 0.01 percentage point. For the lower **2.90%** take rate in the November replay, the calculated cap is about **1.125776%** and the usable weight is **1.12%**. [Recorded test and display correction](docs/validation-and-ai-use.md)

Open **AI evidence** to see the saved Purdue **Qualify** review, including the original response and analyst's reasoning. The saved review, earnings, and valuation work offline after installing dependencies. A new live AI review uses a Purdue credential. [Purdue setup](docs/purdue-setup.md)

## Inputs and reuse

- `figr_integrated_model.py` is an unchanged copy of the Project 1 DCF code. Its source SHA-256 is `fb51bc32aa42bf6172ef528cecb8f06587aa6f0feb8337ee5e81bc2a82981d26`. `screen.py` passes the model's downside, base and upside values in USD per share to the committee screen.
- The historical price is $27.13 at the October 16, 2026 regular-session close. Project 1 used Q2 2026 financial statements and separately dated July financing and September Kiavi events. The market-cap estimate uses 224.378 million basic shares as of August 7, 2026.
- The Streamlit screens adapt Project 2's mandate-screen layout, at baseline commit `bc15cdf3ca4dbf4ec009cdcdf8d31799c3b38b1e`. The FIGR decision uses the capstone mandate.
- Valuation uses Project 1's provisional lender bridge. Downside means a modeled value per share under one scenario. Portfolio loss is the contribution of direct FIGR exposure with the rest of the portfolio held flat.

Read the [decision memo](docs/decision-memo.md), [peer review](output/peer-review.md), and [validation record](docs/validation-and-ai-use.md) for the analysis and the completed student-locked test. The [submission manifest](docs/submission-manifest.md) indexes the submitted evidence.
