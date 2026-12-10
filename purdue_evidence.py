"""Source-grounded Purdue review of the assumption connecting product mix to profitability."""

import json
import os
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import streamlit as st


API = "https://genai.rcac.purdue.edu/api/chat/completions"
MODELS_API = "https://genai.rcac.purdue.edu/api/models"
REVIEW_PATH = Path(__file__).with_name("docs") / "purdue-evidence-review.json"
DECK = "https://investors.figure.com/static-files/0f18d691-6248-437d-bed0-67f1a5849ee5#page=8"
RELEASE = "https://investors.figure.com/news-releases/news-release-details/figure-technology-solutions-reports-third-quarter-2026-results"
# Analyst transcriptions of public quantitative evidence, available November 12.
SOURCES = {
    "products": ("Q3 2026 product gross take rates: HELOC Connect 3.4%, HELOC "
                 "Non-Connect 6.0%, RTL (Connect) 2.0%, DSCR 3.9%."),
    "guidance": ("Q4 2026 consolidated gross take rate guidance: 3.1% to 3.4%. "
                 "Q3 2026 consolidated gross take rate: 3.9%."),
    "margins": ("Q3 adjusted EBITDA margin: 57.7% in 2026 and 55.1% in 2025. "
                "Q3 net income margin: 31.1% in 2026 and 57.4% in 2025."),
}
LINKS = {"products": DECK, "guidance": RELEASE, "margins": RELEASE}
PROMPT = """Review a proposed committee claim about Figure Technology Solutions:
"Rising Figure Connect mix proves it is the lowest-profit-margin business and will reduce cash flow per dollar of volume."
Assess what this evidence supports about the forecast and what evidence is missing. Distinguish product take rate, consolidated margins, and product-level cash conversion. Identify one potential modeling error and explain its decision effect. Use only the supplied evidence cards. Return exactly one JSON object with keys assessment, model_risk, decision_effect (strings), and citations (a list). Include products and margins among the citations. Each citation must contain source_id and quote, an exact passage of at least 12 characters from that card. Do not quote outside the supplied cards.\n\n""" + "\n".join(
    f"{key}: {card}" for key, card in SOURCES.items()
)


def purdue_json(url, payload=None):
    key = os.getenv("GENAI_API_KEY")
    if not key:
        raise ValueError("Set the session API key to connect to Purdue.")
    body = json.dumps(payload).encode() if payload is not None else None
    request = Request(url, data=body, headers={
        "Authorization": "Bearer " + key.strip(), "Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as err:
        detail = ""
        try:
            problem = json.loads(err.read(8192))
            message = problem.get("detail") or problem.get("error") or problem.get("message")
            if isinstance(message, dict):
                message = message.get("message")
            if isinstance(message, str):
                detail = " ".join(message.replace(key.strip(), "[redacted]").split())[:300]
        except (OSError, ValueError, AttributeError):
            pass
        message = f"Purdue returned HTTP {err.code}."
        if detail:
            message += f" {detail}"
        raise ValueError(message) from None
    except (URLError, TimeoutError, ValueError):
        raise ValueError("The endpoint or its response was unavailable. Retry or use the manual protocol.") from None


def available_models():
    response = purdue_json(MODELS_API)
    if not isinstance(response, dict) or not isinstance(response.get("data"), list):
        raise ValueError("Purdue returned an unexpected model list.")
    return sorted({row["id"] for row in response["data"] if isinstance(row, dict)
                   and isinstance(row.get("id"), str) and row["id"]})


def request_review(model):
    model = model.strip()
    if not model:
        raise ValueError("Choose an available Purdue model.")
    payload = {"model": model, "stream": False, "messages": [{"role": "user", "content": PROMPT}]}
    decoded = purdue_json(API, payload)
    try:
        raw = decoded["choices"][0]["message"]["content"]
        if not isinstance(raw, str) or not raw.strip():
            raise ValueError
        return raw, decoded.get("model") or model
    except (ValueError, KeyError, IndexError, TypeError):
        raise ValueError("The endpoint or its response was unavailable. Retry or use the manual protocol.") from None


def check_citations(raw):
    """Structural and source-span check. The reviewer checks entailment and finance logic."""
    try:
        result = json.loads(raw)
    except (ValueError, TypeError):
        return "Expected one JSON object."
    fields = ("assessment", "model_risk", "decision_effect")
    if not isinstance(result, dict) or any(
        not isinstance(result.get(field), str) or not result[field].strip() for field in fields
    ):
        return "Missing assessment, modeling risk, or decision effect."
    cited = set()
    if not isinstance(result.get("citations"), list):
        return "Citations must be a list."
    for item in result["citations"]:
        if not isinstance(item, dict):
            return "Invalid citation."
        source, quote = item.get("source_id"), item.get("quote")
        if not isinstance(source, str) or source not in SOURCES:
            return "Unknown evidence card."
        if not isinstance(quote, str) or len(quote.strip()) < 12 or quote not in SOURCES[source]:
            return "A cited passage does not match the named evidence card."
        cited.add(source)
    if not {"products", "margins"}.issubset(cited):
        return "Product and consolidated margin evidence are both required."
    return ""


def load_recorded_review():
    """Recheck the submitted human review against the current evidence cards."""
    try:
        record = json.loads(REVIEW_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(record, dict):
        return None
    required = ("model", "interaction_date", "route", "analyst_review", "raw_response")
    if any(not isinstance(record.get(key), str) or not record[key].strip() for key in required):
        return None
    if (
        record.get("exact_prompt") != PROMPT
        or record.get("analyst_disposition") not in ("Accept", "Qualify")
        or check_citations(record["raw_response"])
    ):
        return None
    return record


def render(recorded_review):
    """Show the saved review or collect a new session review."""
    st.subheader("Purdue review of the product-mix claim")
    st.caption("The committee's use of the product-profitability claim requires source checks and a documented analyst review.")
    with st.expander("Evidence and exact prompt"):
        st.code(PROMPT, language=None)
        st.markdown(f"[Product disclosure]({DECK}) · [Earnings release]({RELEASE})")
    modes = ["Purdue API", "Manual protocol after API failure"]
    if recorded_review is not None:
        modes.insert(0, "Saved capstone review")
    mode = st.radio("Review route", modes)
    if mode == "Saved capstone review":
        st.success(f"Saved disposition: {recorded_review['analyst_disposition']}. Citation check passed.")
        st.text(f"{recorded_review['model']} · {recorded_review['interaction_date']} · {recorded_review['route']}")
        if recorded_review.get("api_failure"):
            st.text(recorded_review["api_failure"])
        st.subheader("Analyst's recorded review")
        st.text(recorded_review["analyst_review"])
        with st.expander("Original Purdue response"):
            st.code(recorded_review["raw_response"], language="json")
        st.download_button("Download saved evidence record", json.dumps(recorded_review, indent=2),
                           file_name=REVIEW_PATH.name, mime="application/json")
        return True

    if mode == "Purdue API" and st.button("Check available Purdue models"):
        try:
            st.session_state["purdue_models"] = available_models()
        except ValueError as err:
            st.error(str(err))
            st.session_state.pop("purdue_models", None)
    model_options = st.session_state.get("purdue_models")
    if mode == "Purdue API" and model_options:
        preferred_model = os.getenv("GENAI_MODEL") or "gpt-oss:120b"
        index = model_options.index(preferred_model) if preferred_model in model_options else None
        model = st.selectbox("Purdue model ID", model_options, index=index) or ""
    else:
        if mode == "Purdue API" and model_options == []:
            st.warning("Purdue listed no models for this key.")
        model = st.text_input("Purdue model ID", value=os.getenv("GENAI_MODEL") or "gpt-oss:120b")
    raw = ""
    failure = ""
    if mode.startswith("Manual"):
        failure = st.text_input("Describe the API access failure")
        raw = st.text_area("Paste the exact model response to the displayed prompt")
        interaction_date = st.text_input("Date/time of the original manual interaction (include time zone)")
    else:
        if st.button("Request Purdue evidence review"):
            st.session_state.pop("purdue_result", None)
            try:
                raw, returned_model = request_review(model)
                st.session_state.purdue_result = (raw, model, returned_model, datetime.now(timezone.utc).isoformat())
            except ValueError as err:
                st.error(str(err))
        saved = st.session_state.get("purdue_result")
        if saved and model == saved[1]:
            raw, _, model, interaction_date = saved
    if not raw.strip() or not model.strip():
        st.info("System use for this claim is deferred pending evidence.")
        return False
    if mode.startswith("Manual") and (not failure.strip() or not interaction_date.strip()):
        st.info("Enter the access failure and original interaction time to record a manual result.")
        return False
    issue = check_citations(raw)
    st.code(raw, language="json")
    if issue:
        st.error(issue)
    else:
        st.success("Evidence IDs and quoted passages verified. Review the model's interpretation against the sources.")
    # Prevent carrying analyst approval to an edited or regenerated response.
    evidence_id = sha256(json.dumps([raw, model, mode, interaction_date]).encode()).hexdigest()
    disposition = st.selectbox("Analyst disposition", ["Pending", "Accept", "Qualify", "Reject"], key="disposition_" + evidence_id)
    note = st.text_area("Record your challenge, independent source check, and effect on the committee claim",
                        key="challenge_" + evidence_id)
    approved = not issue and bool(note.strip()) and disposition in {"Accept", "Qualify"}
    status = "Eligible for committee review with the recorded disposition" if approved else "Defer use of this claim"
    st.write(status)
    record = dict(model=model, interaction_date=interaction_date, route=mode, api_failure=failure,
                  exact_prompt=PROMPT, source_links=LINKS, raw_response=raw,
                  citation_check=issue or "Passed", analyst_disposition=disposition,
                  analyst_review=note, decision=status, export_utc=datetime.now(timezone.utc).isoformat())
    st.download_button("Download evidence record", json.dumps(record, indent=2),
                       file_name="purdue-evidence-review.json", mime="application/json")
    return approved
