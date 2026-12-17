# Step 32: Create Patient Funnel Data Gap Report

import pandas as pd
import os

funnel_gaps = pd.DataFrame({
    "Funnel Stage": [
        "Ad Click",
        "Enquiry",
        "Consultation",
        "Diagnostics",
        "Booking",
        "Surgery",
        "Follow-up"
    ],
    "Data Availability": [
        "Missing",
        "Missing",
        "Partial",
        "Missing",
        "Available - Appointment Booking",
        "Partial - Aggregate Counts Only",
        "Missing"
    ],
    "Required Data": [
        "Ad clicks, campaign ID, lead ID",
        "Enquiry ID, enquiry date, lead ID",
        "Consultation ID, patient ID, consultation date",
        "Diagnostic ID, patient ID, diagnostic status",
        "Surgery booking ID, patient ID, booking status",
        "Surgery event ID, patient ID, surgery status",
        "Follow-up ID, patient ID, follow-up status"
    ],
    "Action Required": [
        "Request from stakeholder",
        "Request from stakeholder",
        "Request detailed consultation records",
        "Request from stakeholder",
        "Confirm appointment booking definition",
        "Request patient-level surgery records",
        "Request from stakeholder"
    ]
})

output_path = r"D:\pristyn-care-health\outputs\patient_funnel_data_gaps.csv"

funnel_gaps.to_csv(output_path, index=False)

print("PATIENT FUNNEL DATA GAP REPORT")
print("=" * 50)
print(funnel_gaps.to_string(index=False))
print("\nReport saved successfully:", output_path)