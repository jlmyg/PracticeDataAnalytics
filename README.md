# 📊 Healthcare Learner Analytics Dashboard

An interactive dashboard and data integrity report built for an onboarding case study on a dataset of 200 anonymized healthcare platform learners (`candidate_test_dataset.csv`).

This project applies software quality assurance (QA) and reliability engineering principles—focusing on validation, data integrity assertion testing, and anomaly detection—rather than taking raw data at face value.

---

## 🎯 Task Objectives

1. **Engagement Overview:** Categorize users into **Active**, **Dormant**, and **Never-Started** using explicit timestamp and activity boundaries.
2. **Data Integrity Flag:** Audit and document schema violations, impossible values, and chronological logic errors in the raw dataset.
3. **Spam & Anomaly Detection:** Detect bot registrations, duplicate profiles, and low-quality accounts with explicit behavioral heuristics.
4. **Marketing Segmentation:** Derive actionable user groups for targeted re-engagement, upsells, and referral campaigns.
5. **Data Owner Clarification:** Identify the single critical business logic question needed before production deployment.

---

## 🛠️ Stack & Technologies

* **Language:** Python 3.9+
* **Data Manipulation:** `pandas`
* **Dashboard Framework:** `streamlit`
* **Visualization:** `plotly` / `matplotlib`

---

## ⚡ Quickstart

### 1. Clone the repository
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME

# Create virtual environment
python3 -m venv venv

# Activate environment (macOS / Linux):
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

python inspect_data.py

streamlit run app.py