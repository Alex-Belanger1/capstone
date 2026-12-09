# FIGR Committee Screen

Codex assisted with planning, implementation and verification. The student's analysis and committee decision are documented in the final memo when available. This project is for education and is not investment advice.

The app evaluates FIGR for a hypothetical long-term equity committee with zero initial direct exposure. The sidebar offers the October 16 Project 1 replay and a November 16 post-earnings replay. The latter adds reported product economics, historical log-volume fits, a mix-weighted take rate, a five-year equity exit multiple and a Purdue evidence review.

## Run locally

From this directory with Python 3.10:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL shown by Streamlit. Look for **Corporate valuation**, **Portfolio limits**, and **Entry checks**. See the [executed baseline](output/october-replay.md) for the recorded result.

## Inputs and reuse

- `figr_integrated_model.py` is an unchanged copy of the Project 1 DCF code. Its source SHA-256 is `fb51bc32aa42bf6172ef528cecb8f06587aa6f0feb8337ee5e81bc2a82981d26`. `screen.py` passes the model's downside, base and upside values in USD per share to the committee screen.
- The historical price is $27.13 at the October 16, 2026 regular-session close. Project 1 used Q2 2026 financial statements and separately dated July financing and September Kiavi events. The market-cap estimate uses 224.378 million basic shares as of August 7, 2026.
- The Streamlit screens adapt Project 2's mandate-screen layout, at baseline commit `bc15cdf3ca4dbf4ec009cdcdf8d31799c3b38b1e`. The FIGR decision uses the capstone mandate.
- Valuation uses Project 1's provisional lender bridge. Downside means a modeled value per share under one scenario. Portfolio loss is the contribution of direct FIGR exposure with the rest of the portfolio held flat.

For the updated analysis select **November 16 · post-Q3** and open **Five-year model**. Inspect the [post-Q3 results and assumptions](output/post-q3.md) and [peer review](output/peer-review.md). The earnings and model screens run offline. The live evidence step uses a Purdue account credential and requires your independent review. See the [Purdue setup](docs/purdue-setup.md). The formal student-locked test is pending.
