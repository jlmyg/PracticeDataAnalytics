import pandas as pd

def process_learner_data(csv_path="candidate_test_dataset.csv"):
    df = pd.read_csv(csv_path)

    # 1. Convert Date Columns to Datetime
    df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')
    df['last_active_date'] = pd.to_datetime(df['last_active_date'], errors='coerce')

    # 2. Flag Data Integrity Issues & Spam Signals
    flags = []
    
    # Establish max dataset date as reference for freshness
    max_dataset_date = df['last_active_date'].max()

    for idx, row in df.iterrows():
        reasons = []
        
        # QA Bug #1: Chronological Anomaly (Active BEFORE Signup)
        if pd.notnull(row['last_active_date']) and row['last_active_date'] < row['signup_date']:
            reasons.append("Chronological Anomaly (Last Active < Signup)")

        # QA Bug #2: Duplicate Emails or User IDs
        if df[df['email'] == row['email']].shape[0] > 1:
            reasons.append("Duplicate Email Account")
            
        # QA Bug #3: Name Integrity / Test Account
        name_str = str(row['name']).lower()
        if "test" in name_str or "asdf" in name_str or len(name_str.strip()) < 2:
            reasons.append("Test / Disposable Profile Name")

        # QA Bug #4: Disposable / Spam Email Domain
        email_domain = str(row['email']).split('@')[-1] if '@' in str(row['email']) else ''
        if email_domain in ['tempmail.com', 'mailinator.com', 'example.com', 'test.com']:
            reasons.append("Disposable Email Domain")

        # QA Bug #5: Impossible Activity Status Conflict
        # e.g., Completed course status but activity_count is 0
        if row['course_status'] in ['completed', 'in_progress'] and row['activity_count'] == 0:
            reasons.append("Status Conflict (Progress claimed with 0 activity)")

        # Combine flag triggers
        if reasons:
            flags.append("; ".join(reasons))
        else:
            flags.append("Valid Record")

    df['integrity_flag'] = flags
    df['is_valid'] = df['integrity_flag'] == "Valid Record"

    # 3. Categorize Engagement Status (Explicit Rules)
    # Rules:
    # - Never-started: NULL last_active_date OR activity_count == 0
    # - Active: Activity in last 60 days relative to max dataset date
    # - Dormant: Has prior activity, but inactive for > 60 days
    
    def set_engagement(row):
        if pd.isnull(row['last_active_date']) or row['activity_count'] == 0:
            return "Never-Started"
        
        days_inactive = (max_dataset_date - row['last_active_date']).days
        if days_inactive <= 60:
            return "Active"
        else:
            return "Dormant"

    df['engagement_status'] = df.apply(set_engagement, axis=1)

    # 4. Define Marketing Segments
    def set_marketing_segment(row):
        if not row['is_valid']:
            return "Exclude (Flagged / Spam)"
        
        status = row['engagement_status']
        c_status = str(row['course_status']).lower()

        if status == "Never-Started":
            return "Onboarding Nudge (High Priority Drop-off)"
        elif status == "Dormant" and c_status != "completed":
            return "Re-engagement Campaign (Unfinished Course)"
        elif c_status == "completed":
            return "Upsell / Next Certification Campaign"
        elif status == "Active" and c_status == "in_progress":
            return "Referral Program / Advocate Target"
        else:
            return "General Newsletter"

    df['marketing_segment'] = df.apply(set_marketing_segment, axis=1)

    return df

if __name__ == "__main__":
    clean_df = process_learner_data()
    print("=== PROCESSED DATA SAMPLE ===")
    print(clean_df[['user_id', 'engagement_status', 'integrity_flag', 'marketing_segment']].head(10))