
import pandas as pd
from pathlib import Path

# ---------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_DIR / "data"
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------
# 2. LOAD DATASETS
# ---------------------------------------

appointments = pd.read_csv(
    DATA_DIR / "da_healthcare_appointments.csv"
)

satisfaction = pd.read_csv(
    DATA_DIR / "sunrise_patient_satisfaction.csv"
)

resource = pd.read_csv(
    DATA_DIR / "sunrise_resource_utilisation.csv"
)

print("All datasets loaded successfully!")

# ---------------------------------------
# 3. CREATE WORKING COPIES
# ---------------------------------------

appointments_clean = appointments.copy()
satisfaction_clean = satisfaction.copy()
resource_clean = resource.copy()

# ---------------------------------------
# 4. HANDLE MISSING VALUES
# ---------------------------------------

satisfaction_clean["feedback_comment"] = (
    satisfaction_clean["feedback_comment"]
    .fillna("No feedback provided")
)

# ---------------------------------------
# 5. CONVERT DATE COLUMNS
# ---------------------------------------

appointments_clean["booking_date"] = pd.to_datetime(
    appointments_clean["booking_date"],
    errors="coerce"
)

appointments_clean["appointment_date"] = pd.to_datetime(
    appointments_clean["appointment_date"],
    errors="coerce"
)

satisfaction_clean["survey_date"] = pd.to_datetime(
    satisfaction_clean["survey_date"],
    errors="coerce"
)

resource_clean["date"] = pd.to_datetime(
    resource_clean["date"],
    errors="coerce"
)

# ---------------------------------------
# 6. BUSINESS RULE VALIDATION
# ---------------------------------------

bed_issues = resource_clean[
    resource_clean["occupied_beds"] >
    resource_clean["total_beds"]
]

icu_issues = resource_clean[
    resource_clean["icu_beds_occupied"] >
    resource_clean["icu_beds_total"]
]

surgery_issues = resource_clean[
    resource_clean["surgeries_completed"] >
    resource_clean["surgeries_scheduled"]
]

# ---------------------------------------
# 7. DATA QUALITY SUMMARY
# ---------------------------------------

data_quality_summary = pd.DataFrame([
    {
        "Dataset": "Healthcare Appointments",
        "Rows": len(appointments_clean),
        "Columns": len(appointments_clean.columns),
        "Missing Values": appointments_clean.isnull().sum().sum(),
        "Duplicate Rows": appointments_clean.duplicated().sum()
    },
    {
        "Dataset": "Patient Satisfaction",
        "Rows": len(satisfaction_clean),
        "Columns": len(satisfaction_clean.columns),
        "Missing Values": satisfaction_clean.isnull().sum().sum(),
        "Duplicate Rows": satisfaction_clean.duplicated().sum()
    },
    {
        "Dataset": "Resource Utilisation",
        "Rows": len(resource_clean),
        "Columns": len(resource_clean.columns),
        "Missing Values": resource_clean.isnull().sum().sum(),
        "Duplicate Rows": resource_clean.duplicated().sum()
    }
])

# ---------------------------------------
# 8. DATA QUALITY ISSUE LOG
# ---------------------------------------

data_quality_issues = pd.DataFrame([
    {
        "Dataset": "Patient Satisfaction",
        "Issue": "Missing feedback comments",
        "Affected Records": satisfaction["feedback_comment"].isna().sum(),
        "Action": "Filled with No feedback provided",
        "Status": "Handled"
    },
    {
        "Dataset": "Resource Utilisation",
        "Issue": "Occupied beds exceed total beds",
        "Affected Records": len(bed_issues),
        "Action": "Flagged for stakeholder clarification",
        "Status": "Pending"
    },
    {
        "Dataset": "Resource Utilisation",
        "Issue": "ICU occupancy exceeds ICU capacity",
        "Affected Records": len(icu_issues),
        "Action": "Flagged for stakeholder clarification",
        "Status": "Pending"
    },
    {
        "Dataset": "Resource Utilisation",
        "Issue": "Completed surgeries exceed scheduled surgeries",
        "Affected Records": len(surgery_issues),
        "Action": "Flagged for stakeholder clarification",
        "Status": "Pending"
    }
])

# ---------------------------------------
# 9. BASELINE METRICS
# ---------------------------------------

baseline_metrics = pd.DataFrame([
    ["Total Appointments", len(appointments_clean), "Count"],
    ["No-Show Appointments", int(appointments_clean["no_show"].sum()), "Count"],
    ["No-Show Rate", round(appointments_clean["no_show"].mean() * 100, 2), "%"],
    ["Average Waiting Time", round(appointments_clean["wait_time_mins"].mean(), 2), "Minutes"],
    ["Average Consultation Time", round(appointments_clean["consultation_mins"].mean(), 2), "Minutes"],
    ["Average Doctor Rating", round(satisfaction_clean["doctor_rating"].mean(), 2), "Out of 5"],
    ["Average Nurse Rating", round(satisfaction_clean["nurse_rating"].mean(), 2), "Out of 5"],
    ["Average Cleanliness Rating", round(satisfaction_clean["cleanliness_rating"].mean(), 2), "Out of 5"],
    ["Average Billing Clarity Rating", round(satisfaction_clean["billing_clarity_rating"].mean(), 2), "Out of 5"],
    ["Overall Satisfaction", round(satisfaction_clean["overall_satisfaction"].mean(), 2), "Out of 5"],
    ["Recommendation Yes Rate", round((satisfaction_clean["would_recommend"] == "Yes").mean() * 100, 2), "%"],
    ["Average Doctor Attendance", round(resource_clean["doctor_attendance_pct"].mean(), 2), "%"],
    ["Average Nurse Attendance", round(resource_clean["nurse_attendance_pct"].mean(), 2), "%"]
], columns=["Metric", "Value", "Unit"])

# ---------------------------------------
# 10. SAVE REPORTS
# ---------------------------------------

data_quality_summary.to_csv(
    OUTPUT_DIR / "data_quality_summary.csv",
    index=False
)

data_quality_issues.to_csv(
    OUTPUT_DIR / "data_quality_issue_log.csv",
    index=False
)

baseline_metrics.to_csv(
    OUTPUT_DIR / "baseline_metrics_report.csv",
    index=False
)

# ---------------------------------------
# 11. SAVE CLEANED DATASETS
# ---------------------------------------

appointments_clean.to_csv(
    OUTPUT_DIR / "appointments_clean.csv",
    index=False
)

satisfaction_clean.to_csv(
    OUTPUT_DIR / "satisfaction_clean.csv",
    index=False
)

resource_clean.to_csv(
    OUTPUT_DIR / "resource_clean.csv",
    index=False
)

# ---------------------------------------
# 12. FINAL SUMMARY
# ---------------------------------------

print("\nDATA PIPELINE COMPLETED")
print("=" * 50)

print("Appointments:", appointments_clean.shape)
print("Satisfaction:", satisfaction_clean.shape)
print("Resource:", resource_clean.shape)

print("\nRESOURCE DATA ISSUES")
print("Bed Issues:", len(bed_issues))
print("ICU Issues:", len(icu_issues))
print("Surgery Issues:", len(surgery_issues))

print("\nAll reports and cleaned datasets saved in outputs!")
# Step 31: Check Patient Funnel Data Availability

print("APPOINTMENTS COLUMNS")
print("=" * 50)
print(appointments_clean.columns.tolist())

print("\nSATISFACTION COLUMNS")
print("=" * 50)
print(satisfaction_clean.columns.tolist())

print("\nRESOURCE COLUMNS")
print("=" * 50)
print(resource_clean.columns.tolist())
