# SEC EDGAR Filing Compliance & Risk Control Dashboard (2020–2026)

🔗 **[View Interactive Dashboard on Tableau Public](https://public.tableau.com/app/profile/saurabh.suman2435/viz/SECEDGARFilingComplianceRiskControlDashboard/SECRiskControlDashboard?publish=yes)**

![SEC EDGAR Filing Compliance & Risk Control Dashboard](dashboard_preview.png)

## About This Project
Publicly traded companies in the U.S. are required to submit quarterly (`10-Q`) and annual (`10-K`) financial reports to the SEC by strict deadlines. Missing a deadline points to potential operational or compliance issues, while submitting an amended filing (`10-Q/A` or `10-K/A`) means a company had to revise previously reported financial numbers—a key signal of restatement risk.

I built this project using **Python, Alteryx, and Tableau** to process **1,88,784 corporate filings (2020–2026)**, verify that record counts stay consistent across every processing stage, and present compliance performance in a clear, single-screen control dashboard.

---

## Key Findings from the Data
* **Overall SLA Compliance:** Out of **1,88,784** filings analyzed, **1,45,237 (76.9%)** were submitted on time (`1,10,926` quarterly `10-Q` and `34,311` annual `10-K` filings).
* **Late & Review Flags:** **34,313** filings missed their standard deadline or required review (`19,381` `10-Q` and `14,932` `10-K`).
* **Restatement Risk:** **9,234** filings were amended submissions (`5,951` `10-K/A` and `3,283` `10-Q/A`), showing that annual reports generate nearly twice as many post-filing revisions as quarterly reports.
* **Recurring Q1 Bottlenecks:** Multi-year quarterly trends show a consistent dip in on-time submissions every Q1 between 2020 and 2026, driven by the heavier reporting workload of annual `10-K` filings.
* **High-Risk Entity Watchlist:** Ranking companies by total compliance flags highlights concentrated risk among repeat filers—led by **Santander Drive** (`190` flags), followed by **World Omni Auto** and **Hyundai ABS Funding**.

---

## How the Workflow Works
1. **Data Filtering (`prepare_data.py`):** Cleaned and filtered ~230 MB of raw SEC EDGAR index files (`filing_index.csv` and `company_filing_edges.csv`) to isolate periodic and amended filings from 2020 onward.
2. **Reconciliation & Status Rules (`sec_risk_reconciliation.yxmd`):** Built an Alteryx workflow to join company metadata, compare submission dates against statutory deadlines, classify each record into `On-Time`, `Late / Review`, or `Restatement Risk`, and output `reconciliation_audit_log.csv` to verify that input and output row counts match with zero discrepancies.
3. **Control Dashboard (`SEC_EDGAR_Compliance_Risk_Control.twbx`):** Connected the verified dataset to Tableau to track headline compliance KPIs, quarterly trends, form-type breakdowns, and the top 10 flagged entities.

---

## Files in This Repository
* `dashboard_preview.png` — High-resolution image of the final Tableau dashboard
* `prepare_data.py` — Python script for initial manifest filtering and schema cleanup
* `sec_risk_reconciliation.yxmd` — Alteryx workflow for data joining, deadline checks, and audit logging
* `reconciliation_audit_log.csv` — Reconciliation log confirming row-count tie-outs across processing stages
* `SEC_EDGAR_Compliance_Risk_Report.pdf` — Printable PDF export of the dashboard
* `SEC_EDGAR_Compliance_Risk_Control.twbx` — Packaged Tableau workbook with embedded data

*(Note: Raw SEC index CSVs exceed GitHub's 25 MB browser upload limit and are stored locally.)*
