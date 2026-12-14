# AI-Powered Banking Financial Analysis and Report Generator

## Project Overview

This project is Part 2 of the Banking Financial Risk Analytics Capstone Project.

It extends Part 1 by developing an AI-powered application using Python, Streamlit, and Ollama.

The application analyzes cleaned banking data, calculates financial KPIs, generates AI-powered business insights, answers banking questions, and creates downloadable Word reports.

## Technologies Used

- Python
- Pandas
- Streamlit
- Ollama
- Llama 3.2 3B
- OpenPyXL
- Python-docx
- Microsoft Excel
- GitHub

## Project Features

1. Excel Workbook Upload
2. Workbook Validation
3. Financial KPI Calculations
4. Loan Portfolio Analysis
5. Branch Performance Analysis
6. Risk Distribution Analysis
7. AI Executive Summary
8. Business Insights and Recommendations
9. Natural Language Question Answering
10. Word Report Generation and Download

## Dataset

The application uses:

Banking_Risk_Analysis_Cleaned.xlsx

The workbook contains four main sheets:

1. Customer_Details
2. Loan_Applications
3. Repayment_History
4. Branch_Details

## Financial KPIs

The application calculates:

1. Total Customers
2. Total Loans
3. Total Branches
4. Total Loan Amount
5. Average Loan Amount
6. Total Amount Due
7. Total Amount Paid
8. Outstanding Amount
9. Overdue Loans
10. Collection Rate (%)
11. Outstanding Rate (%)
12. Approval Rate (%)
13. High Risk Accounts

## AI Integration

The application uses Ollama with the llama3.2:3b model.

AI is used to:

- Generate executive summaries
- Explain financial performance
- Identify business insights
- Recommend management actions
- Answer questions about banking data

All financial calculations are performed using Python.

The AI model interprets the calculated results.

## Project Files

app.py
    Main Streamlit application.

validation.py
    Validates uploaded Excel workbooks.

analysis.py
    Calculates financial KPIs and business summaries.

ai_report.py
    Integrates Ollama for AI analysis and Q&A.

report_builder.py
    Generates downloadable Word reports.

requirements.txt
    Lists Python dependencies.

sample_reports/
    Contains generated management reports.

## Installation

Step 1: Install Python.

Step 2: Create and activate a virtual environment.

Step 3: Install dependencies:

pip install -r requirements.txt

Step 4: Install Ollama.

Step 5: Download the AI model:

ollama pull llama3.2:3b

## Run the Application

Open PowerShell in the project root.

Activate the existing virtual environment:

.\venv\Scripts\Activate.ps1

Navigate to the application folder:

cd Part_2_AI_Report_Generator

Run:

streamlit run app.py

Open:

http://localhost:8501

## How to Use

1. Open the Streamlit application.
2. Upload Banking_Risk_Analysis_Cleaned.xlsx.
3. Verify the financial KPIs.
4. Review loan, branch, and risk analysis.
5. Click Generate AI Report.
6. Read the executive summary and recommendations.
7. Ask banking-related questions.
8. Download Management_Report.docx.

## Output

The application generates:

Management_Report.docx

The report includes:

- Executive Summary
- Financial KPIs
- Loan Portfolio Analysis
- Branch Performance
- Risk Distribution
- Business Insights
- Management Recommendations
- Conclusion

## Limitations

- The dataset contains synthetic banking records.
- AI responses should be checked against Python-calculated KPIs.
- The application uses a locally installed Ollama model.
- Risk categories are analytical indicators, not official credit scores.


## Conclusion

This project demonstrates the integration of Python, Streamlit, Ollama, and Microsoft Excel to create an AI-powered banking financial analysis and reporting application.