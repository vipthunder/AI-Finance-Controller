from __future__ import annotations

import csv
import io
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

# Streamlit Cloud may put dashboard/ rather than the repository root on
# sys.path because this entrypoint lives in a subdirectory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_generation.generator import SyntheticDataGenerator
from src.evaluation.evaluator import Evaluator
from src.pipeline.reconciliation_pipeline import ReconciliationPipeline
from src.schemas.ground_truth import GroundTruthStore


st.set_page_config(
    page_title="AI Finance Controller",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .stApp { background: #f5f7fb; }
      [data-testid="stSidebar"] { background: #101b32; }
      [data-testid="stSidebar"] * { color: #eef3ff !important; }
      .hero { padding: 1.45rem 1.7rem; border-radius: 18px;
        background: linear-gradient(115deg,#101b32,#174c6b); color: white; margin-bottom: 1.2rem; }
      .hero h1 { margin: 0; font-size: 2.1rem; }
      .hero p { margin: .45rem 0 0; color: #d5e8f3; }
      div[data-testid="stMetric"] { background: white; padding: 1rem;
        border: 1px solid #e5eaf2; border-radius: 14px; }
    </style>
    <div class="hero">
      <h1>AI Finance Controller</h1>
      <p>Reconcile ledger, bank, and invoice records with explainable decisions and reviewable exceptions.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("Reconciliation")
mode = st.sidebar.radio("Choose data", ["Try the demo", "Upload CSV files"])

EXPECTED_COLUMNS = {
    "Ledger": {"ledger_id", "posting_date", "amount", "currency", "vendor_account", "reference"},
    "Bank": {"transaction_id", "value_date", "settled_amount", "currency_code", "statement_narrative", "ref_code"},
    "Invoices": {"internal_invoice_id", "invoice_date", "total_amount", "billing_currency", "supplier_name", "invoice_number"},
}


def parse_csv(upload: Any, label: str) -> list[dict[str, str]]:
    try:
        text = upload.getvalue().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(text))
        rows = list(reader)
    except (UnicodeDecodeError, csv.Error) as exc:
        raise ValueError(f"{label}: could not read this CSV ({exc}). Save it as UTF-8 CSV and try again.") from exc
    columns = set(reader.fieldnames or [])
    missing = EXPECTED_COLUMNS[label] - columns
    if missing:
        raise ValueError(f"{label}: missing required columns: {', '.join(sorted(missing))}")
    if not rows:
        raise ValueError(f"{label}: the CSV has a header but no data rows.")
    return rows


def run_reconciliation(ledger: list[dict], bank: list[dict], invoices: list[dict], truth: GroundTruthStore | None):
    result = ReconciliationPipeline().run(ledger, bank, invoices)
    metrics = Evaluator(truth).evaluate_pipeline_result(result) if truth is not None else None
    st.session_state["reconciliation"] = {
        "result": result,
        "metrics": metrics,
        "demo": truth is not None,
        "source_counts": {"Ledger": len(ledger), "Bank": len(bank), "Invoices": len(invoices)},
    }


if mode == "Try the demo":
    st.sidebar.markdown("Generate realistic sample transactions and compare the results against known answers.")
    transaction_count = st.sidebar.slider("Sample transactions", 20, 200, 60, 10)
    seed = st.sidebar.number_input("Random seed", min_value=0, max_value=999999, value=42)
    run_clicked = st.sidebar.button("Run demo", type="primary", use_container_width=True)
else:
    st.sidebar.markdown("Upload one CSV for each source. The files need the column names shown below.")
    ledger_file = st.sidebar.file_uploader("Ledger CSV", type="csv", key="ledger_upload")
    bank_file = st.sidebar.file_uploader("Bank CSV", type="csv", key="bank_upload")
    invoice_file = st.sidebar.file_uploader("Invoices CSV", type="csv", key="invoice_upload")
    run_clicked = st.sidebar.button(
        "Reconcile uploaded files", type="primary", use_container_width=True,
        disabled=not all([ledger_file, bank_file, invoice_file]),
    )

if run_clicked:
    try:
        with st.spinner("Reconciling records and preparing the report…"):
            if mode == "Try the demo":
                dataset = SyntheticDataGenerator(seed=int(seed)).generate(int(transaction_count))
                run_reconciliation(dataset.ledger_records, dataset.bank_records, dataset.invoice_records, dataset.ground_truth_store)
            else:
                ledger_rows = parse_csv(ledger_file, "Ledger")
                bank_rows = parse_csv(bank_file, "Bank")
                invoice_rows = parse_csv(invoice_file, "Invoices")
                run_reconciliation(ledger_rows, bank_rows, invoice_rows, None)
        st.success("Reconciliation finished.")
    except (ValueError, KeyError, TypeError) as exc:
        st.error(str(exc))
    except Exception as exc:
        st.error(f"The reconciliation could not be completed: {exc}")

report = st.session_state.get("reconciliation")
if report is None:
    st.info("Choose **Try the demo** or upload three CSV files, then run a reconciliation from the sidebar.")
    st.subheader("CSV formats for uploads")
    st.caption("Each CSV must include these column names (additional columns are allowed). Dates may use YYYY-MM-DD or MM/DD/YYYY.")
    st.code(
        "Ledger:   ledger_id, posting_date, amount, currency, vendor_account, reference\n"
        "Bank:     transaction_id, value_date, settled_amount, currency_code, statement_narrative, ref_code\n"
        "Invoices: internal_invoice_id, invoice_date, total_amount, billing_currency, supplier_name, invoice_number",
        language="text",
    )
else:
    result = report["result"]
    metrics = report["metrics"]
    decisions = result.decisions
    resolved = sum(d.status.value == "RESOLVED" for d in decisions)
    exceptions = sum(d.status.value == "EXCEPTION" for d in decisions)
    superseded = sum(d.status.value == "SUPERSEDED" for d in decisions)
    records_total = sum(report["source_counts"].values())

    if not report["demo"]:
        st.info("Uploaded file results show operational counts. Precision, recall, and F1 need known matches (ground truth), which uploaded files do not provide.")

    kpis = st.columns(5)
    kpis[0].metric("Records", records_total)
    kpis[1].metric("Resolved", resolved)
    kpis[2].metric("Exceptions", exceptions)
    kpis[3].metric("Superseded", superseded)
    kpis[4].metric("Runtime", f"{result.processing_time_ms:.1f} ms")

    if metrics is not None:
        st.subheader("Accuracy against sample ground truth")
        accuracy = st.columns(4)
        accuracy[0].metric("Precision", f"{metrics.precision:.1%}")
        accuracy[1].metric("Recall", f"{metrics.recall:.1%}")
        accuracy[2].metric("F1 score", f"{metrics.f1_score:.1%}")
        accuracy[3].metric("Candidate recall", f"{metrics.raw_candidate_recall:.1%}")

    left, right = st.columns(2)
    with left:
        st.subheader("Records by source")
        st.bar_chart(pd.DataFrame({"Records": report["source_counts"]}))
    with right:
        st.subheader("Pipeline stages")
        st.bar_chart(pd.DataFrame({"Matches": {
            "Exact": result.exact_match_count,
            "Fuzzy": result.fuzzy_match_count,
            "AI verified": result.ai_match_count,
        }}))

    tab_decisions, tab_exceptions, tab_audit = st.tabs(["Decisions", "Exceptions", "Audit trail"])
    decision_rows = [
        {
            "Record": d.record_id,
            "Status": d.status.value,
            "Matched with": ", ".join(d.matched_with_ids),
            "Stage": d.stage_resolved or "—",
            "Confidence": round(d.confidence, 3),
            "Reason": d.exception_reason.value if d.exception_reason else d.rationale,
        }
        for d in decisions
    ]
    with tab_decisions:
        st.dataframe(pd.DataFrame(decision_rows), use_container_width=True, hide_index=True)
    with tab_exceptions:
        exception_rows = [row for row in decision_rows if row["Status"] == "EXCEPTION"]
        if exception_rows:
            st.dataframe(pd.DataFrame(exception_rows), use_container_width=True, hide_index=True)
        else:
            st.success("No exceptions to review.")
    with tab_audit:
        audit_rows = [entry.model_dump(mode="json") for entry in result.audit_trail.entries]
        st.caption(f"{len(audit_rows)} recorded events")
        st.dataframe(pd.DataFrame(audit_rows), use_container_width=True, hide_index=True)

    st.subheader("Download results")
    downloads = st.columns(3)
    downloads[0].download_button("Decisions JSON", json.dumps([d.model_dump(mode="json") for d in decisions], indent=2), "decisions.json", "application/json", use_container_width=True)
    downloads[1].download_button("Audit trail JSON", json.dumps([e.model_dump(mode="json") for e in result.audit_trail.entries], indent=2), "audit-trail.json", "application/json", use_container_width=True)
    downloads[2].download_button("Metrics JSON", json.dumps(metrics.to_dict() if metrics else {
        "records": records_total, "resolved": resolved, "exceptions": exceptions,
        "superseded": superseded, "processing_time_ms": result.processing_time_ms,
    }, indent=2), "metrics.json", "application/json", use_container_width=True)
