
import openpyxl
import os

WORKBOOK_NAME = "AURA_Workplace_Database.xlsx"


def load_workbook():
    if not os.path.exists(WORKBOOK_NAME):
        raise FileNotFoundError("AURA database could not be found.")

    workbook = openpyxl.load_workbook(WORKBOOK_NAME)

    return workbook

def find_job(job_id):
    workbook = load_workbook()
    sheet = workbook["Jobs"]

# Search through each row, skipping the headings
    for row in sheet.iter_rows(min_row=2):
# Check whether the JOB ID matches 
        if str(row[0].value) == str(job_id):
# Return all the job information as a dictionary
            return {
                "Job ID": row[0].value,
                "Client ID": row[1].value,
                "Description": row[2].value,
                "Status": row[3].value,
                "Priority": row[4].value,
                "Date Created": row[5].value,
                "Last Updated": row[6].value,
                "Assigned Employee": row[7].value,
                "Due Date": row[8].value,
                "Internal Notes": row[9].value,
                "Latest Progress Update": row[10].value
            }
# Return None if no matching jobs exist
    return None