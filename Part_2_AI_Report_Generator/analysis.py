import pandas as pd


def calculate_kpis(data):

    customers = data["Customer_Details"]
    loans = data["Loan_Applications"]
    repayments = data["Repayment_History"]
    branches = data["Branch_Details"]

    total_customers = customers["Customer_ID"].nunique()

    total_loans = loans["Loan_ID"].nunique()

    total_branches = branches["Branch_ID"].nunique()

    total_loan_amount = loans["Loan_Amount"].sum()

    total_due = repayments["Amount_Due"].sum()

    total_paid = repayments["Amount_Paid"].sum()

    outstanding_amount = (
        repayments["Amount_Due"]
        - repayments["Amount_Paid"]
    ).clip(lower=0).sum()

    overdue_loans = repayments[
        repayments["Clean_Payment_Status"] == "Overdue"
    ]["Loan_ID"].nunique()

    average_loan_amount = (
        total_loan_amount / total_loans
        if total_loans > 0
        else 0
    )

    collection_rate = (
        total_paid / total_due * 100
        if total_due > 0
        else 0
    )

    outstanding_rate = (
        outstanding_amount / total_due * 100
        if total_due > 0
        else 0
    )

    approved_loans = loans[
        loans["Loan_Status"] == "Approved"
    ].shape[0]

    approval_rate = (
        approved_loans / total_loans * 100
        if total_loans > 0
        else 0
    )

    high_risk_accounts = repayments[
        repayments["Risk_Category"].isin(
            ["High Risk", "Critical Risk"]
        )
    ]["Loan_ID"].nunique()

    return {
        "Total Customers": total_customers,
        "Total Loans": total_loans,
        "Total Branches": total_branches,
        "Total Loan Amount": round(total_loan_amount, 2),
        "Average Loan Amount": round(average_loan_amount, 2),
        "Total Amount Due": round(total_due, 2),
        "Total Amount Paid": round(total_paid, 2),
        "Outstanding Amount": round(outstanding_amount, 2),
        "Overdue Loans": overdue_loans,
        "Collection Rate (%)": round(collection_rate, 2),
        "Outstanding Rate (%)": round(outstanding_rate, 2),
        "Approval Rate (%)": round(approval_rate, 2),
        "High Risk Accounts": high_risk_accounts
    }


def risk_distribution(data):

    repayments = data["Repayment_History"]

    risk_summary = (
        repayments["Risk_Category"]
        .value_counts()
        .reset_index()
    )

    risk_summary.columns = [
        "Risk_Category",
        "Count"
    ]

    return risk_summary


def loan_type_summary(data):

    loans = data["Loan_Applications"]

    summary = (
        loans.groupby("Loan_Type")["Loan_Amount"]
        .sum()
        .reset_index()
    )

    return summary


def branch_performance(data):

    loans = data["Loan_Applications"]
    branches = data["Branch_Details"]

    summary = (
        loans.groupby("Branch_ID")
        .agg(
            Total_Loans=("Loan_ID", "count"),
            Total_Loan_Amount=("Loan_Amount", "sum")
        )
        .reset_index()
    )

    summary = summary.merge(
        branches,
        on="Branch_ID",
        how="left"
    )

    return summary.sort_values(
        by="Total_Loan_Amount",
        ascending=False
    )


def top_branch(data):

    branch_df = branch_performance(data)

    top = branch_df.iloc[0]

    return {
        "Branch_Name": top["Branch_Name"],
        "Loan_Amount": float(top["Total_Loan_Amount"])
    }


def top_loan_type(data):

    loan_df = loan_type_summary(data)

    top = loan_df.sort_values(
        by="Loan_Amount",
        ascending=False
    ).iloc[0]

    return {
        "Loan_Type": top["Loan_Type"],
        "Loan_Amount": float(top["Loan_Amount"])
    }


def generate_business_context(data):

    top_branch_info = top_branch(data)

    top_loan_info = top_loan_type(data)

    risk_df = risk_distribution(data)

    return {
        "Top Branch": top_branch_info,
        "Top Loan Type": top_loan_info,
        "Risk Distribution": risk_df.to_dict(
            orient="records"
        )
    }