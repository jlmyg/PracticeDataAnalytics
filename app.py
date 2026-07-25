import streamlit as st
import pandas as pd
from clean_data import process_learner_data

# Set page layout
st.set_page_config(page_title="Learner Analytics Dashboard", layout="wide")

# Title & Context
st.title("📊 Healthcare Platform Learner Analytics")
st.caption("Data Reliability & Engagement Overview | Case Study Analysis")

# Load and process dataset
@st.cache_data
def load_data():
    return process_learner_data()

df = load_data()

# Global Data Filter Switch
show_all = st.sidebar.checkbox("Include Flagged/Spam Accounts in View", value=False)
if show_all:
    filtered_df = df
    st.sidebar.warning("⚠️ Currently showing ALL 200 records (including flagged bugs/spam).")
else:
    filtered_df = df[df['is_valid']]
    st.sidebar.success(f"✅ Showing {len(filtered_df)} verified genuine learner records.")

# High-Level Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Records", len(df))
col2.metric("Verified Valid Users", len(df[df['is_valid']]))
col3.metric("Flagged Integrity/Spam", len(df[~df['is_valid']]))
col4.metric("Active Learners", len(filtered_df[filtered_df['engagement_status'] == "Active"]))

st.divider()

# Dashboard Tabs for All 5 Tasks
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Engagement Overview", 
    "2. Data Integrity Flags", 
    "3. Spam & Anomaly View", 
    "4. Marketing Segments", 
    "5. Data Owner Question"
])

# --- TASK 1: ENGAGEMENT OVERVIEW ---
with tab1:
    st.header("1. Engagement Overview")
    st.markdown("""
    **Definitions Applied:**
    * **Active:** Has logged activity (`activity_count > 0`) within the last 60 days of dataset activity.
    * **Dormant:** Has started/performed activity in the past, but inactive for > 60 days.
    * **Never-Started:** Has a signup record, but `last_active_date` is `NULL` or `activity_count == 0`.
    """)
    
    engagement_counts = filtered_df['engagement_status'].value_counts().reset_index()
    engagement_counts.columns = ['Status', 'Learner Count']
    
    col_chart, col_data = st.columns([2, 1])
    with col_chart:
        st.bar_chart(data=engagement_counts, x='Status', y='Learner Count')
    with col_data:
        st.dataframe(engagement_counts, hide_index=True, use_container_width=True)

# --- TASK 2 & 3: INTEGRITY & SPAM DETECTION ---
with tab2:
    st.header("2. Data Integrity Audit")
    st.write("Sanity assertions detected schema violations and chronological errors in raw records:")
    
    buggy_records = df[df['integrity_flag'] != "Valid Record"]
    st.dataframe(buggy_records[['user_id', 'name', 'email', 'signup_date', 'last_active_date', 'integrity_flag']], use_container_width=True)

with tab3:
    st.header("3. Spam & Low-Quality Account Signals")
    st.markdown("""
    **Signals Used to Detect Non-Genuine Users:**
    1. **Identity Noise:** Names containing `"Test"`, `"asdf"`, or blank characters.
    2. **Disposable Domains:** Accounts registered with `@tempmail.com`, `@mailinator.com`, etc.
    3. **Duplicate Accounts:** Identical email addresses registered multiple times.
    4. **Logic Bugs:** `last_active_date` timestamp occurring before the `signup_date`.
    5. **Status Conflicts:** `course_status` marked as 'completed' or 'in_progress' despite `activity_count == 0`.
    """)
    
    spam_summary = df['integrity_flag'].value_counts().reset_index()
    spam_summary.columns = ['Flag Category', 'Count']
    st.table(spam_summary)

# --- TASK 4: MARKETING SEGMENTS ---
with tab4:
    st.header("4. Targeted Marketing Segments")
    st.write("Derived actionable user cohorts based on valid engagement and course completion status:")
    
    mkt_summary = filtered_df['marketing_segment'].value_counts().reset_index()
    mkt_summary.columns = ['Cohort Segment', 'Target Count']
    st.bar_chart(data=mkt_summary, x='Cohort Segment', y='Target Count')
    
    selected_segment = st.selectbox("Filter User List by Segment:", filtered_df['marketing_segment'].unique())
    segment_users = filtered_df[filtered_df['marketing_segment'] == selected_segment]
    st.dataframe(segment_users[['user_id', 'name', 'email', 'course_name', 'course_status', 'engagement_status']], use_container_width=True)

# --- TASK 5: DATA OWNER CLARIFYING QUESTION ---
with tab5:
    st.header("5. Single Critical Question for the Data Owner")
    
    st.info("""
    ### ❓ Critical Clarifying Question:
    **"What exact system event triggers the `last_active_date` timestamp, and how are timezones standardized across user logs?"**
    """)
    
    st.markdown("""
    #### 💡 Why This Question is Essential Before Production Deployment:
    * **Risk of False Positives:** If `last_active_date` updates on passive background events (such as password resets, automated email pings, or API status syncs) rather than genuine course interaction, our **Active Learner** count will be artificially inflated.
    * **Impact on Marketing:** Automated re-engagement workflows might skip users who haven't actually engaged with healthcare modules in months simply because an automated system job updated their `last_active_date`.
    * **Mitigation Taken in Dashboard:** We constrained active status strictly to accounts where `activity_count > 0` alongside a recent `last_active_date`.
    """)