import pandas as pd

REQUIRED_SHEETS = [
    "Customer_Details",
    "Loan_Applications",
    "Repayment_History",
    "Branch_Details"
]

REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID",
        "Customer_Name",
        "Branch_ID"
    ],

    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Amount",
        "Loan_Status",
        "Branch_ID"
    ],

    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Amount_Due",
        "Amount_Paid",
        "Risk_Category"
    ],

    "Branch_Details": [
        "Branch_ID",
        "Branch_Name"
    ]
}


def load_and_validate_workbook(uploaded_file):

    excel_file = pd.ExcelFile(uploaded_file)

    # Validate sheets
    missing_sheets = [
        sheet
        for sheet in REQUIRED_SHEETS
        if sheet not in excel_file.sheet_names
    ]

    if missing_sheets:
        raise ValueError(
            f"Missing required sheets: {missing_sheets}"
        )

    data = {}

    # Validate columns
    for sheet in REQUIRED_SHEETS:

        df = pd.read_excel(
            uploaded_file,
            sheet_name=sheet
        )

        missing_columns = [
            col
            for col in REQUIRED_COLUMNS[sheet]
            if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"{sheet} missing columns: {missing_columns}"
            )

        data[sheet] = df

    return data