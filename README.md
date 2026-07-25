# Healthcare Learner Analytics Dashboard

An interactive dashboard and data integrity report built for an onboarding case study on a dataset of 200 anonymized healthcare platform learners (candidate_test_dataset.csv).

This project applies software quality assurance (QA) and reliability engineering principles—focusing on validation, data integrity assertion testing, and anomaly detection—rather than taking raw data at face value.

---

## Task Objectives

1. Engagement Overview: Categorize users into Active, Dormant, and Never-Started using explicit timestamp and activity boundaries.
2. Data Integrity Flag: Audit and document schema violations, impossible values, and chronological logic errors in the raw dataset.
3. Spam & Anomaly Detection: Detect bot registrations, duplicate profiles, and low-quality accounts with explicit behavioral heuristics.
4. Marketing Segments: Derive actionable user groups for targeted re-engagement, upsells, and referral campaigns.
5. Data Owner Clarification: Identify the single critical business logic question needed before production deployment.

---

## Stack & Requirements

* Python 3.10 or higher
* Libraries: pandas, streamlit

---

## Setup & Execution Guide

### 1. Clone the Repository
git clone git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

### 2. Set Up Virtual Environment & Dependencies
python3 -m venv venv

# On macOS / Linux:
source venv/bin/activate
# On Windows (PowerShell):
# .\venv\Scripts\Activate.ps1

# Install required packages
pip install pandas streamlit

### 3. Save Requirements File
pip freeze > requirements.txt

### 4. Run the Streamlit Dashboard
streamlit run app.py

Note: Running streamlit run app.py will automatically trigger the clean_data.py data processing pipeline on startup.

---

## Data Integrity & QA Methodology

Instead of silently dropping or mutating bad records, this pipeline applies an assertion-first testing strategy:
* Uniqueness Assertions: Flags duplicate user_id and email records.
* Chronological Logic Checks: Catches records where last_active_date < signup_date.
* Boundary & Conflict Validations: Identifies status conflicts (e.g., progress claimed with 0 activity count).
* Identity & Domain Filtering: Identifies disposable email domains (@tempmail.com, @mailinator.com) and test profile names.
* Explicit Tagging: Categorizes valid vs. flagged accounts explicitly using an is_valid schema mask to preserve auditability for stakeholders.