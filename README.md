# Banking Financial Risk Analytics

## Project Overview

This project analyzes banking loan portfolios, repayment behavior, and financial risks using Python, Excel, Power BI, and GitHub.

The project consists of three phases:

1. Data Generation using Python
2. Data Cleaning and Validation using Excel
3. Dashboard Development using Power BI

The goal is to identify repayment trends, outstanding balances, and financial risk indicators that can help bank management make informed decisions.

--------------------------------------------------

## Technologies Used

- Python
- Pandas
- Faker
- OpenPyXL
- Microsoft Excel
- Power BI Desktop
- GitHub

--------------------------------------------------

## Project Structure

Banking-Financial-Risk-Analytics

Python/
    generate_banking_data.py

Excel/
    Banking_Risk_Analysis_Raw.xlsx
    Banking_Risk_Analysis_Cleaned.xlsx

PowerBI/
    Banking_Risk_Dashboard.pbix

Documentation/
    Business_Insights.md

README.md

--------------------------------------------------

## Dataset Description

Customer_Details
- Customer ID
- Customer Name
- Age
- Employment Type
- Monthly Income
- City
- Branch ID

Loan_Applications
- Loan ID
- Customer ID
- Loan Type
- Loan Amount
- Interest Rate
- Loan Tenure
- EMI Amount
- Application Date
- Loan Status
- Branch ID

Repayment_History
- Repayment ID
- Loan ID
- Due Date
- Payment Date
- Amount Due
- Amount Paid
- Payment Status

Branch_Details
- Branch ID
- Branch Name
- City
- Region

--------------------------------------------------

## Phase 1 - Data Generation

A synthetic banking dataset was generated using Python.

Activities:
- Created 510 customer records
- Created 700 loan applications
- Created 3000 repayment records
- Created 20 branch records
- Introduced controlled data quality issues

Output:
Banking_Risk_Analysis_Raw.xlsx

--------------------------------------------------

## Phase 2 - Data Cleaning and Validation

The raw dataset was cleaned using Microsoft Excel.

Activities:
- Removed duplicates
- Standardized labels
- Fixed missing values
- Corrected date formats
- Validated relationships
- Generated summary reports

Output:
Banking_Risk_Analysis_Cleaned.xlsx

--------------------------------------------------

## Phase 3 - Power BI Dashboard

Developed an interactive Power BI dashboard with three pages.

1. Executive Financial Overview
   - Total Customers
   - Total Loans
   - Total Loan Amount
   - Total Repayments
   - Outstanding Amount

2. Loan Portfolio Analysis
   - Loan Type Analysis
   - Branch Analysis
   - Customer Segment Analysis

3. Repayment and Risk Analysis
   - Repayment Trends
   - Risk Categories
   - Collection Performance
   - Outstanding Balances

--------------------------------------------------

## How to Run

python generate_banking_data.py

## Key Performance Indicators

Customers: 500

Loan Applications: 697

Repayment Records: 2994

Branches: 20

Total Loan Amount: ₹1.34 Billion

Total Amount Due: ₹85.10 Million

Total Repayments Received: ₹73.98 Million

Total Outstanding Amount: ₹11.33 Million

--------------------------------------------------

## Business Insights

1. The bank manages a diversified loan portfolio with 697 loan applications.

2. The customer base consists of 500 customers across 20 branches.

3. Repayment collection performance is strong compared to the total amount due.

4. Outstanding balances should be monitored regularly.

5. High-Risk and Critical-Risk accounts require priority attention.

--------------------------------------------------

## Management Recommendations

- Prioritize recovery efforts for High-Risk accounts.
- Monitor overdue repayments regularly.
- Implement early-warning systems for delinquent loans.
- Review branch-level risk exposure.
- Use dashboard-driven monitoring for decision making.

--------------------------------------------------

## Learning Outcomes

- Python Data Generation
- Data Cleaning and Validation
- Excel Data Analysis
- Power BI Dashboard Development
- DAX Measures
- Financial Risk Analytics
- GitHub Version Control

--------------------------------------------------



## Conclusion

This project demonstrates an end-to-end banking analytics workflow from data generation to business intelligence reporting. The solution helps analyze loan portfolios, monitor repayment performance, identify financial risks, and support data-driven decision-making.