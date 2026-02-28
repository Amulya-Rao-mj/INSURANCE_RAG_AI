import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

def log_to_sheets(data):
    scope = ["https://spreadsheets.google.com/feeds",
             "https://www.googleapis.com/auth/drive"]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )
    client = gspread.authorize(creds)

    sheet = client.open("Insurance_Risk_log").sheet1

    sheet.append_row([
        str(datetime.now()),    
        data["coverage_status"],
        data["risk_score"],
        data["risk_level"],
        ", ".join(data["matched_clauses"])
    ])
    