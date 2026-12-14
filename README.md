# AI Finance Controller 

### Multi-Source Financial Reconciliation Engine

An automated system for matching transactions across ledgers, bank statements, and invoices.

Financial records from different systems rarely look identical. Vendor names change, references differ, settlement dates move, and duplicate records can appear.

This project combines **exact matching, fuzzy matching, AI verification, deterministic validation, exception handling, and audit logging** to reconcile those records safely.

> **AI proposes. Deterministic controls decide.**

---

## Objective

> Automatically match transactions from the ledger, bank statements, and invoices accurately and safely.

---

## The Problem

The same business transaction can look different across financial systems.

For example:

```text
Ledger
Vendor:    AMAZON WEB SERVICES INC
Amount:    $10,000
Reference: REF-1042

Bank
Vendor:    AWS US-EAST-1
Amount:    $9,980
Reference: ACH-7781

Invoice
Vendor:    AMZN WEB SERVICES
Amount:    $10,000
Reference: INV-4821
```

These records can represent the same underlying transaction.

A simple exact matcher may fail to connect them.

Amounts can also differ because of fees.

Dates can differ because of settlement delays.

Duplicates can appear in individual source systems.

The system needs to handle these cases without creating incorrect financial matches.

---

# Architecture

Use this **black-and-white Mermaid diagram** in your Finance Controller README.

\#chatgpt-mermaid-\_r_1nt\_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_1nt\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_1nt\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_1nt\_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-\_r_1nt\_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_1nt\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_1nt\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_1nt\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_1nt\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_1nt\_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_1nt\_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_1nt\_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-\_r_1nt\_ p{margin:0;}#chatgpt-mermaid-\_r_1nt\_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_1nt\_ .label text,#chatgpt-mermaid-\_r_1nt\_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .node rect,#chatgpt-mermaid-\_r_1nt\_ .node circle,#chatgpt-mermaid-\_r_1nt\_ .node ellipse,#chatgpt-mermaid-\_r_1nt\_ .node polygon,#chatgpt-mermaid-\_r_1nt\_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .rough-node .label text,#chatgpt-mermaid-\_r_1nt\_ .node .label text,#chatgpt-mermaid-\_r_1nt\_ .image-shape .label,#chatgpt-mermaid-\_r_1nt\_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-\_r_1nt\_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .rough-node .label,#chatgpt-mermaid-\_r_1nt\_ .node .label,#chatgpt-mermaid-\_r_1nt\_ .image-shape .label,#chatgpt-mermaid-\_r_1nt\_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-\_r_1nt\_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_1nt\_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_1nt\_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_1nt\_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-\_r_1nt\_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-\_r_1nt\_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_1nt\_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_1nt\_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-\_r_1nt\_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-\_r_1nt\_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_1nt\_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-\_r_1nt\_ .icon-shape,#chatgpt-mermaid-\_r_1nt\_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-\_r_1nt\_ .icon-shape p,#chatgpt-mermaid-\_r_1nt\_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-\_r_1nt\_ .icon-shape .label rect,#chatgpt-mermaid-\_r_1nt\_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_1nt\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_1nt\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_1nt\_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_1nt\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_1nt\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_1nt\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_1nt\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_1nt\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_1nt\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_1nt\_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-\_r_1nt\_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-\_r_1nt\_ .node tspan[font-weight="normal"],#chatgpt-mermaid-\_r_1nt\_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-\_r_1nt\_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .node rect,#chatgpt-mermaid-\_r_1nt\_ .node circle,#chatgpt-mermaid-\_r_1nt\_ .node ellipse,#chatgpt-mermaid-\_r_1nt\_ .node polygon,#chatgpt-mermaid-\_r_1nt\_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_1nt\_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-\_r_1nt\_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-\_r_1nt\_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-\_r_1nt\_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_1nt\_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}#chatgpt-mermaid-\_r_1nt\_ .bw rect{fill:rgb(255, 255, 255)!important;stroke:rgb(0, 0, 0)!important;color:rgb(0, 0, 0)!important;stroke-width:1.5px!important;}#chatgpt-mermaid-\_r_1nt\_ .bw polygon{fill:rgb(255, 255, 255)!important;stroke:rgb(0, 0, 0)!important;color:rgb(0, 0, 0)!important;stroke-width:1.5px!important;}#chatgpt-mermaid-\_r_1nt\_ .bw ellipse{fill:rgb(255, 255, 255)!important;stroke:rgb(0, 0, 0)!important;color:rgb(0, 0, 0)!important;stroke-width:1.5px!important;}#chatgpt-mermaid-\_r_1nt\_ .bw circle{fill:rgb(255, 255, 255)!important;stroke:rgb(0, 0, 0)!important;color:rgb(0, 0, 0)!important;stroke-width:1.5px!important;}#chatgpt-mermaid-\_r_1nt\_ .bw path{fill:rgb(255, 255, 255)!important;stroke:rgb(0, 0, 0)!important;color:rgb(0, 0, 0)!important;stroke-width:1.5px!important;}#chatgpt-mermaid-\_r_1nt\_ .bw tspan{fill:rgb(0, 0, 0)!important;}Financial Data SourcesBank Statements · Ledger ·InvoicesIngestion & NormalizerCanonical Vendor Catalog ·Legal Suffix StrippingMulti-Signal CandidateGeneratorReference · Entity · ProximityBlockingExact MatcherFuzzy ScorerRapidFuzzFuzzy ScoreDirect Fuzzy MatchAI VerifierGemini · LLMProviderAbstractionAI Confidence ≥ 0.75?Collision & Competition PolicyLosing Matches →SUPERSEDEDDeterministic ValidatorAmounts · Dates · Currencies ·Duplicate ClonesValidation ResultDecision ControllerException InvestigatorHuman-in-the-Loop ReviewResolved MatchImmutable Audit TrailAudit & Decision Recordsaudit.json · decisions.jsonExact PairsUnmatched CandidatesScore ≥ 0.850.50 ≤ Score < 0.85Score < 0.50YesNoPASSFAIL

GitHub will render white nodes, black borders, black text, and black arrows.
```

# How It Works

## 1. Ingestion and Normalization

The project works with three source systems:

```text
data/raw/
├── ledger.csv
├── bank.csv
└── invoices.csv
```

Each source uses different field names and formats.

The normalizer converts them into a common internal representation.

It handles:

* Date normalization
* Amount normalization
* Currency normalization
* Vendor normalization
* Whitespace and punctuation cleanup
* Legal suffix handling
* Canonical entity mapping

### Example

```text
"AMAZON WEB SERVICES INC."
            ↓
"AMAZON WEB SERVICES"
```

Known aliases can also map to the same canonical entity.

```text
"AWS"
"AWS US-EAST-1"
"AMZN WEB SERVICES"
            ↓
AMAZON WEB SERVICES
```

This gives the matching stages a consistent view of the data.

---

# 2. Candidate Generation

The system does not compare every record with every other record.

Instead, it generates a smaller set of plausible candidates.

Three blocking strategies are used.

### Reference Blocking

Records sharing useful reference evidence become candidates.

```text
REF-1042
   │
   ├── Ledger L-1042
   └── Bank B-1042
```

### Entity Blocking

Records mapped to the same canonical entity can become candidates.

```text
MICROSOFT AZURE
MS AZURE COMPUTING
AZURE
```

### Proximity Blocking

Candidates can also be generated using amount and date proximity.

Current candidate-generation limits include:

```text
Maximum date difference:        14 days
Maximum percentage difference:  20%
Maximum absolute difference:    $30
```

This reduces the search space before fuzzy scoring.

---

# 3. Exact Matching

Exact matching handles the strongest cases first.

Example:

```text
Ledger
Date:       2024-05-20
Amount:     $147.52
Currency:   USD
Vendor:     STRIPE
```

```text
Bank
Date:       2024-05-20
Amount:     $147.52
Currency:   USD
Vendor:     STRIPE
```

When the relevant attributes agree, the relationship can be resolved deterministically.

There is no need to involve AI.

---

# 4. Fuzzy Matching

Some valid matches are not exact.

The fuzzy matcher uses RapidFuzz.

The composite score uses:

```text
Vendor similarity   → 40%
Amount similarity   → 40%
Date similarity     → 20%
```

### Example

```text
Ledger
Vendor: LATHAM & WATKINS LLP
Amount: $4,850
Date:   2024-08-12
```

```text
Bank
Vendor: L&W LEGAL
Amount: $4,850
Date:   2024-08-13
```

The vendor names differ.

The amount matches exactly.

The dates are close.

This is the type of case where fuzzy matching can identify a likely relationship.

---

# 5. Confidence Routing

The fuzzy score determines what happens next.

```text
Score ≥ 0.85
      ↓
Direct fuzzy match
```

Ambiguous candidates enter AI verification:

```text
0.50 ≤ Score < 0.85
      ↓
AI verification
```

This prevents straightforward transactions from unnecessarily going through an LLM.

---

# 6. AI Verification

AI is used only for ambiguous candidate pairs.

The project uses a provider abstraction:

```text
BaseLLMProvider
      │
      ├── MockLLMProvider
      │
      └── LiveLLMProvider
```

The AI verifier produces a structured recommendation.

Conceptually:

```json
{
  "match": true,
  "confidence": 0.91,
  "reason": "Entity aliases and financial attributes are consistent.",
  "discrepancies": [
    "Settlement date differs by one day"
  ]
}
```

The recommendation is only a proposal.

AI does not directly commit the transaction.

---

# 7. Deterministic Financial Validation

Every proposed match passes through deterministic validation.

The validator checks:

* Currency consistency
* Absolute amount difference
* Relative amount difference
* Date difference
* Duplicate conflicts
* Same-source restrictions

Current validation limits are:

```text
Maximum absolute amount difference: $28
Maximum relative difference:        5%
Maximum date difference:             10 days
```

### Example

```text
Ledger → $10,000
Bank   → $10,900
```

The AI might consider them related.

However:

```text
Absolute difference = $900
Relative difference = 9%
```

The validator rejects the proposal.

```text
AI             → MATCH
Validator      → FAIL
Final decision → EXCEPTION
```

This keeps financial authority outside the LLM.

---

# 8. Collision Handling

A collision occurs when multiple proposals compete for the same record.

For example:

```text
Ledger L-101
     │
     ├── Bank B-201
     │
     └── Bank B-202
```

Both candidates may look plausible.

Only one relationship can become the final match.

Suppose B-201 wins:

```text
L-101 ─────► B-201
             WINNER

L-101 ─────► B-202
             SUPERSEDED
```

The losing proposal is not silently discarded.

It is recorded as `SUPERSEDED`.

This preserves complete decision accounting.

---

# 9. Exception Handling

Some records cannot be safely reconciled automatically.

These cases move into an exception queue.

Current reason codes include:

```text
AMBIGUOUS
LIKELY_DUPLICATE
VALIDATION_FAILED
NO_CANDIDATE
```

### Example

```text
Record: B-1042
Amount: $5,000

Reason:
LIKELY_DUPLICATE

Suggested action:
Review against the original settlement.
```

The exception investigator also provides suggested remediation actions.

---

# 10. Canonical Financial Accounting

A source record is not the same thing as a business transaction.

Suppose the same transaction appears in three systems:

```text
Ledger   → $1,000
Bank     → $1,000
Invoice  → $1,000
```

There are three source records.

There is only one underlying business transaction.

A naive sum gives:

```text
$3,000
```

The actual business value is:

```text
$1,000
```

The project therefore separates source-level records from canonical transactions.

```text
Source Records
      ↓
Matched Relationships
      ↓
Canonical Transaction
      ↓
Business Value
```

This prevents double counting.

---

# End-to-End Example

Consider:

```text
Ledger
Vendor:    Latham & Watkins LLP
Amount:    $8,500
Date:      2024-06-30
Reference: REF-9012
```

```text
Bank
Vendor:    L&W Legal
Amount:    $8,480
Date:      2024-07-02
Reference: ACH-7712
```

The system processes them as follows:

```text
1. Normalize vendor names
            ↓
2. Map entities to canonical representations
            ↓
3. Generate a candidate pair
            ↓
4. Calculate fuzzy similarity
            ↓
5. Route the ambiguous case to AI
            ↓
6. AI proposes a match
            ↓
7. Validator checks amount, date, currency, and duplicates
            ↓
8. Proposal passes
            ↓
9. Transaction is resolved
```

This shows where each stage contributes.

---

# Benchmark Results

The included benchmark contains:

```text
Canonical transactions:     60
Source records:             179
Ground-truth relationships: 172
```

Current results:

| Metric                        |                 Result |
| ----------------------------- | ---------------------: |
| Candidate Recall              |               **100%** |
| Relationship Precision        |               **100%** |
| Relationship Recall           |               **100%** |
| Relationship F1               |               **100%** |
| Fully Reconciled Transactions |            **60 / 60** |
| Unresolved Transactions       |                  **0** |
| Incorrectly Matched Value     |                 **$0** |
| Duplicate Escape Rate         |                  **0** |
| Critical Error Rate           |                  **0** |
| Silent Drop Count             |                  **0** |
| Audit Trail Integrity         |               **100%** |
| Throughput                    | **~2,700 records/sec** |

The benchmark results are generated from the project's evaluation pipeline.

---

# AI Contribution

The benchmark routed ambiguous candidates through AI verification.

```text
AI Invocations        144
AI Accepted            23
AI Committed            21
AI Validation Failed    2
```

The two validation failures are important.

They show that an AI recommendation does not automatically become a financial match.

---

# Financial Results

The benchmark reports:

```text
Total canonical business value:
$182,008.84
```

Fully reconciled value:

```text
$182,008.84
```

Unresolved canonical value:

```text
$0.00
```

Incorrectly matched value:

```text
$0.00
```

Source-level values can be higher because the same transaction appears across multiple systems.

---

# Engineering Challenges

## 1. Silent AI Decisions

An accepted AI proposal could collide with an earlier match.

The proposal could previously disappear without a terminal state.

The project now records the losing proposal as:

```text
SUPERSEDED
```

This makes decision accounting explicit.

---

## 2. Candidate Recall Measurement

Candidate recall should measure candidate generation itself.

Exact matches should not inflate that metric.

The evaluation separates:

```text
Raw candidate recall
Exact match coverage
Final reconciliation recall
```

This provides a clearer measurement of the matching pipeline.

---

## 3. Financial Double Counting

Summing all Ledger, Bank, and Invoice values can count the same transaction multiple times.

Canonical transaction accounting prevents this.

---

## 4. Live AI Failures

A failed live LLM call should not silently become mock output.

The live provider reports failures explicitly.

This prevents a provider outage from appearing as successful AI verification.

---

# Audit Trail

The pipeline records reconciliation decisions and processing events.

Generated outputs include:

```text
outputs/
├── audit/
│   ├── audit.json
│   └── audit_trail.json
│
├── decisions/
│   └── decisions.json
│
└── reports/
    ├── metrics.json
    └── exceptions.json
```

These outputs allow inspection of:

* Matching decisions
* AI proposals
* Validation results
* Superseded proposals
* Exceptions
* Evaluation metrics

---

# Testing

The project contains **171 automated tests**.

Run them with:

```bash
python -m pytest tests/ -v
```

The tests cover:

```text
Normalization
Candidate Generation
Exact Matching
Fuzzy Matching
AI Verification
Deterministic Validation
Decision Accounting
Exception Handling
Financial Value Reconciliation
Audit Consistency
Reproducibility
Configuration
Integration Scenarios
```

Failure scenarios are also tested.

Examples include:

```text
Duplicate conflicts
Currency mismatches
Validation failures
Competing proposals
Silent drops
Candidate recall
Financial value reconciliation
```

---

# Reproducibility

The synthetic dataset uses:

```text
Seed = 42
```

The default benchmark uses:

```text
MockLLMProvider
```

This makes benchmark execution reproducible without external API calls.

Live AI verification can be enabled separately.

---

# Configuration

Important thresholds are centralized in:

```text
configs/thresholds.yaml
```

Example:

```yaml
router:
  high_confidence: 0.85
  mid_band_min: 0.50

ai_verification:
  acceptance_threshold: 0.75
  provider: "mock"

validator:
  max_amount_abs_tolerance: 28.0
  max_amount_pct_tolerance: 0.05
  max_date_tolerance_days: 10

candidate_generation:
  max_date_diff_days: 14
  max_amount_pct_diff: 0.20
  max_amount_abs_diff: 30.0

scoring:
  weight_name: 0.40
  weight_amount: 0.40
  weight_date: 0.20
```

This keeps important behavior configurable.

---

# Project Structure

```text
AI Finance Controller/
│
├── configs/
│   ├── settings.yaml
│   └── thresholds.yaml
│
├── data/
│   ├── raw/
│   │   ├── bank.csv
│   │   ├── invoices.csv
│   │   └── ledger.csv
│   │
│   └── ground_truth/
│       └── ground_truth.json
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── audit/
│   ├── decisions/
│   └── reports/
│
├── scripts/
│   ├── evaluate.py
│   ├── generate_data.py
│   ├── run_demo.py
│   └── run_pipeline.py
│
├── src/
│   ├── audit/
│   ├── config.py
│   ├── controller/
│   ├── data_generation/
│   ├── evaluation/
│   ├── ingestion/
│   ├── investigation/
│   ├── matching/
│   ├── pipeline/
│   ├── schemas/
│   ├── validation/
│   └── verification/
│
├── tests/
│
├── pyproject.toml
└── README.md
```

---

# Installation

Install the project with:

```bash
pip install -e .
```

For development and testing:

```bash
pip install -e ".[dev]"
```

---

# Running the Project

## Run the reconciliation pipeline

```bash
python scripts/run_pipeline.py
```

## Run the full evaluation

```bash
python scripts/evaluate.py
```

This generates:

```text
outputs/reports/metrics.json
outputs/reports/exceptions.json
outputs/decisions/decisions.json
outputs/audit/audit.json
```

## Run the demo

```bash
python scripts/run_demo.py
```

## Generate synthetic data

```bash
python scripts/generate_data.py
```

## Run all tests

```bash
python -m pytest tests/ -v
```

---

# Technology Stack

| Technology      | Purpose                    |
| --------------- | -------------------------- |
| Python          | Core implementation        |
| Pydantic        | Data models and validation |
| RapidFuzz       | Fuzzy matching             |
| PyYAML          | Configuration              |
| Python-dateutil | Date handling              |
| Rich            | Terminal reporting         |
| Streamlit       | Dashboard                  |
| Pytest          | Automated testing          |
| Gemini          | Live AI verification       |

---

# Limitations

The current pipeline processes records in memory.

It is designed around the included buildathon-scale workload.

For larger datasets, candidate generation could be distributed.

Possible future infrastructure includes:

```text
Apache Spark
Kafka
Distributed processing
Partitioned pipelines
```

Financial tolerances are intentionally conservative.

Cases outside those limits are routed for human review.

The benchmark uses a mock AI provider for reproducibility.

Live AI mode depends on external API availability.

---

# Final Principle

The system separates matching, AI reasoning, and financial control.

> **AI proposes. Deterministic controls decide.**
